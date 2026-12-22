$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$Marker = '<!-- managed-by: projectsetup/scripts/install_skills.sh -->'
$Usage = 'Usage: powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1 [-DryRun] [-Uninstall]'
$Skills = @('pumba-local-first', 'pumba-hosted-only', 'pumba-update-readme', 'pumba-doctor', 'pumba-git', 'pumba-review', 'pumba-release')
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)

$DryRun = $false
$Mode = 'install'
$script:Conflicts = 0

foreach ($arg in $args) {
    $option = [string]$arg
    if ($option -ieq '-DryRun') {
        $DryRun = $true
    }
    elseif ($option -ieq '-Uninstall') {
        $Mode = 'uninstall'
    }
    elseif ($option -ieq '-Help' -or $option -ieq '-h') {
        [Console]::Out.WriteLine($Usage)
        exit 0
    }
    else {
        [Console]::Error.WriteLine("Error: unknown option: $option")
        [Console]::Error.WriteLine($Usage)
        exit 2
    }
}

$RepoDir = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).ProviderPath
$RepoForward = $RepoDir.Replace('\', '/')

$HomeDir = $env:USERPROFILE
if ([string]::IsNullOrEmpty($HomeDir) -or -not (Test-Path -LiteralPath $HomeDir -PathType Container)) {
    [Console]::Error.WriteLine('Error: USERPROFILE is not a directory')
    exit 1
}

foreach ($skill in $Skills) {
    $template = Join-Path $RepoDir ".agents\global-skills\$skill\SKILL.md"
    if (-not (Test-Path -LiteralPath $template -PathType Leaf)) {
        [Console]::Error.WriteLine("Error: Missing template: $template")
        exit 1
    }
}

function Write-Report {
    param(
        [string]$Label,
        [string]$Message,
        [switch]$ToStderr
    )
    $prefix = ''
    if ($DryRun) {
        $prefix = '[dry-run] '
    }
    $line = $prefix + ('{0,-12}{1}' -f $Label, $Message)
    if ($ToStderr) {
        [Console]::Error.WriteLine($line)
    }
    else {
        [Console]::Out.WriteLine($line)
    }
}

function Write-Conflict {
    param(
        [string]$Agent,
        [string]$Skill,
        [string]$Target
    )
    $script:Conflicts = $script:Conflicts + 1
    Write-Report -Label 'conflict' -Message ('{0}/{1}: {2} exists and was not created by this installer' -f $Agent, $Skill, $Target) -ToStderr
}

function Test-PathExists {
    param([string]$Path)
    return ($null -ne (Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue))
}

function Test-Managed {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) {
        return $false
    }
    $item = Get-Item -LiteralPath $Path -Force
    if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
        return $false
    }
    $skillFile = Join-Path $Path 'SKILL.md'
    if (-not (Test-Path -LiteralPath $skillFile -PathType Leaf)) {
        return $false
    }
    $text = [System.IO.File]::ReadAllText($skillFile, $Utf8NoBom)
    return $text.Contains($Marker)
}

function Get-RenderedTemplate {
    param([string]$TemplatePath)
    $text = [System.IO.File]::ReadAllText($TemplatePath, $Utf8NoBom)
    return $text.Replace('{{PROJECTSETUP_DIR}}', $RepoForward)
}

function Install-Skill {
    param(
        [string]$Agent,
        [string]$Skill,
        [string]$Target
    )
    $template = Join-Path $RepoDir ".agents\global-skills\$Skill\SKILL.md"
    $rendered = Get-RenderedTemplate -TemplatePath $template
    $skillFile = Join-Path $Target 'SKILL.md'
    $message = $Agent + '/' + $Skill + ': ' + $Target

    if (Test-PathExists -Path $Target) {
        if (-not (Test-Managed -Path $Target)) {
            Write-Conflict -Agent $Agent -Skill $Skill -Target $Target
            return
        }
        $existing = [System.IO.File]::ReadAllText($skillFile, $Utf8NoBom)
        if ([string]::Equals($existing, $rendered, [StringComparison]::Ordinal)) {
            Write-Report -Label 'unchanged' -Message $message
            return
        }
        Write-Report -Label 'updated' -Message $message
    }
    else {
        Write-Report -Label 'installed' -Message $message
        if (-not $DryRun) {
            New-Item -ItemType Directory -Path $Target -Force | Out-Null
        }
    }

    if (-not $DryRun) {
        $tmp = Join-Path $Target 'SKILL.md.tmp'
        [System.IO.File]::WriteAllText($tmp, $rendered, $Utf8NoBom)
        Move-Item -LiteralPath $tmp -Destination $skillFile -Force
    }
}

function Uninstall-Skill {
    param(
        [string]$Agent,
        [string]$Skill,
        [string]$Target
    )
    $message = $Agent + '/' + $Skill + ': ' + $Target

    if (-not (Test-PathExists -Path $Target)) {
        Write-Report -Label 'absent' -Message $message
        return
    }
    if (-not (Test-Managed -Path $Target)) {
        Write-Conflict -Agent $Agent -Skill $Skill -Target $Target
        return
    }
    if (-not $DryRun) {
        Remove-Item -LiteralPath (Join-Path $Target 'SKILL.md') -Force
        $remaining = @(Get-ChildItem -LiteralPath $Target -Force)
        if ($remaining.Count -eq 0) {
            Remove-Item -LiteralPath $Target -Force
        }
        else {
            Write-Report -Label 'warning' -Message ('{0}/{1}: {2} kept, it contains other files' -f $Agent, $Skill, $Target) -ToStderr
        }
    }
    Write-Report -Label 'removed' -Message $message
}

function Invoke-LegacySkill {
    param(
        [string]$Agent,
        [string]$Skill,
        [string]$Target
    )
    $skillFile = Join-Path $Target 'SKILL.md'
    if ((Test-PathExists -Path $skillFile) -or
        ((Test-PathExists -Path $Target) -and -not (Test-Path -LiteralPath $Target -PathType Container))) {
        Uninstall-Skill -Agent $Agent -Skill $Skill -Target $Target
    }
    elseif (Test-PathExists -Path $Target) {
        $item = Get-Item -LiteralPath $Target -Force
        if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
            Uninstall-Skill -Agent $Agent -Skill $Skill -Target $Target
        }
    }
}

function Invoke-Agent {
    param(
        [string]$Agent,
        [string]$ConfigDir,
        [string]$SkillsDir
    )
    if (-not (Test-Path -LiteralPath $ConfigDir -PathType Container)) {
        Write-Report -Label 'skipped' -Message ('{0}: not installed' -f $Agent)
        return
    }
    foreach ($skill in $Skills) {
        $target = Join-Path $SkillsDir $skill
        $legacy = switch ($skill) {
            'pumba-local-first' { 'pumba-projectsetup' }
            'pumba-hosted-only' { 'pumba-projectsetup-ai' }
            default { '' }
        }
        if ($Mode -eq 'uninstall') {
            Uninstall-Skill -Agent $Agent -Skill $skill -Target $target
            if ($legacy) {
                Invoke-LegacySkill -Agent $Agent -Skill $legacy -Target (Join-Path $SkillsDir $legacy)
            }
        }
        else {
            $previousConflicts = $script:Conflicts
            Install-Skill -Agent $Agent -Skill $skill -Target $target
            if ($legacy -and $script:Conflicts -eq $previousConflicts) {
                Invoke-LegacySkill -Agent $Agent -Skill $legacy -Target (Join-Path $SkillsDir $legacy)
            }
        }
    }
}

Invoke-Agent -Agent 'claude' -ConfigDir (Join-Path $HomeDir '.claude') -SkillsDir (Join-Path $HomeDir '.claude\skills')
Invoke-Agent -Agent 'codex' -ConfigDir (Join-Path $HomeDir '.codex') -SkillsDir (Join-Path $HomeDir '.codex\skills')
Invoke-Agent -Agent 'opencode' -ConfigDir (Join-Path $HomeDir '.config\opencode') -SkillsDir (Join-Path $HomeDir '.config\opencode\skills')
Invoke-Agent -Agent 'antigravity' -ConfigDir (Join-Path $HomeDir '.gemini\config') -SkillsDir (Join-Path $HomeDir '.gemini\config\skills')

[Console]::Out.WriteLine("Source: $RepoForward")

if ($script:Conflicts -gt 0) {
    exit 1
}
exit 0
