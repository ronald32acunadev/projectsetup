# Hybrid skills — feature/hybrid-skills
Deliver approved [stories](../../docs/userstories/hybrid-skills/README.md) in order. ask-on-risk (~440 authored lines). Runner: python3 -m pytest tests/ -q -p no:cacheprovider.
## Specs
S1 "mi proyecto son skill" — hybrid skills US-01–05, explicit commands plus supported contextual matching.
S2 "puedes utilizar context7 para buscar las mejores practicas de github o control de versiones" — installers and checks US-06–07; see approved criteria.
S3 "al finalizar me explicas cómo utilizar las skills correctamente." — US-08.
## Tasks
T1 S1 inline instructions + independent contract verification; a6f58b3 partial, review declined, pending client activation.
T2 S2 hosted installer edits per AI skill; planner tests and configuration; local checks passed, remote proof pending.
T3 S3 inline documentation; walkthrough verified.
## Log
L1 /pumba-projectsetup-ai Podemos hacer entonces las mejoras mas que todo mi proyecto son skill pero luego de hacer estas mejoras puedes decirme como utilizarlo correctamente , puedes utilizar context7 para buscar las mejores practicas de github o control de versiones
L2 OK apruebo el backlog, vamos con todas las historias y al finalizar me explicas cómo utilizar las skills correctamente.
L3 "Siii" — include previous changes. 2ba3001 backlog, 2b82b55 prior guidance, 100 lines, medium under_budget from 2d071df.
L4 a6f58b3: manual routing passed, live discovery not verified. 338 cumulative authored lines. Risk item 3; assessment high, provider consent medium pending (review-33d5c6176aaf3be2). No installer edits yet.
L5 User: "2". Native declined_this_candidate for a6f58b3. T2 started.
L6 T2 RED both installers missing doctor; GREEN 23 installer, 30 total. Independent checks passed. T3 started, grouped with installation docs.
L7 T2–T3: Risk item 5 (installers and CI). Both disposable walkthroughs passed. No unrelated command output differences. 30 passed, no skips. No actual remote PR or live client activation.
L8 T2/T3 commit 5347e66 (+163/-21, 522 cumulative authored lines). High risk item 5; review-36404787fc35ec1f awaiting candidate consent. Spanish usage delivered.
L9 User: "1". R3-1 YAML regression RED then 31 passed at 589228b. Native validator accepted original fix but rejected new whitespace boundary R3-1-REG-1 (reproduced: parenthesized command fails). S2 blocked, correction exhausted; no release authorized.
L10 User: "Si". Released rejected terminal review-36404787fc35ec1f without approval. S2 US-07 AC-02: restored punctuation compatibility, regression RED to GREEN, 4 focused and 32 total passed. Remote PR and live discovery still pending.
