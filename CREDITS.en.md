# Credits and influences

[Русский](CREDITS.md) · **English**

MatrixBound is the name for Stefan Somin's documented workflow and portfolio format. Invariant-based testing, trust-boundary analysis, negative controls and regression testing are established practices; this project does not claim to have invented them.

- [Sera5imSec's EKS boundary matrix CI](https://github.com/Sera5imSec/eks-boundary-matrix-ci) and [Browser Use Agent matrices](https://github.com/Sera5imSec/browser-use-agent-matrices) influenced the matrix-first organization and the boundary-graph presentation. Our graphs use green for normal scenarios and pink for negative scenarios, with outcomes and evidence stated separately. [Legend](docs/READING-GUIDE.md).
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) describes deny-by-default authorization and checks on every request.
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) discusses permissions, parameter validation and independent enforcement at tool boundaries.
- [NVIDIA garak](https://github.com/NVIDIA/garak) is referenced as a complementary probing framework. No comparative superiority result is claimed here.

The linked case studies identify their upstream projects, tested revisions, authorship, fix provenance and evidence limits. MatrixBound branding does not change those attributions.

AI assists with code analysis, scenario suggestions, documentation and visual assets. The new documentation scaffold and burger teaching example were prepared with Codex assistance. The separate Programming Practice repository is reserved for Stefan's own implementation exercises and records their status honestly.
