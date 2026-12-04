# Working on MatrixBound

[Русский](AGENTS.md) · **English**

Read `AI_CONTEXT.md`, then `PROJECTS.json` and the relevant case's `GUIDE.md` before changing or describing this portfolio. `CURRENT_STATE.json` is a dated snapshot; query the actual HEAD and Actions when a fresh execution status is needed. Other assistants may need the user to attach these files explicitly.

## Accuracy

- Preserve the distinction between original findings, known-bug reproduction, local/upstream fixes, seeded faults and planned work.
- Never describe a saved-evidence CI check as a fresh run of its original target.
- Keep scope, tested revisions, independent observations and limits beside each result.
- Do not infer pass/fail from graph colors or treat every matrix row as a vulnerability.
- Preserve attribution to Sera5imSec, upstream maintainers and established testing practices.
- Keep private repositories private; do not copy private source into this public guide.

## Maintenance

`PROJECTS.json` is the canonical project catalog. After factual updates run:

```sh
python scripts/render_context.py
python scripts/check_docs.py
python -m unittest discover -s tests -v
```

Do not rewrite historical case evidence to make a current check pass. Explain the changed scope instead. Do not count unimplemented infrastructure plans as test coverage.

## Teaching preference

Stefan wants to write his new programming exercises and future agent-security library himself. Explain concepts, give a small task, and review his attempt. Do not automatically implement those exercises or claim the AI-generated teaching example is his unaided work. An explicit later request can authorize implementation.
