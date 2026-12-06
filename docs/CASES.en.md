# Case studies and recorded results

[Русский](CASES.md) · **English**

[Home](../README.en.md) · [Reading guide (Russian)](READING-GUIDE.md) · [Machine-readable catalog](../PROJECTS.json)

The labels distinguish original findings, known-bug reproductions, synthetic integration failures and educational faults. Counts belong to the stated experiment, not to the method as a whole.

| Project | Work classification | Current CI |
| --- | --- | --- |
| [FastMCP / MCP Python SDK](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/GUIDE.md) | Known-bug reproduction and proposed-fix verification | Saved-evidence checks |
| [Browser Use](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/GUIDE.md) | Locally reproduced navigation-policy defect | Saved evidence + synthetic oracle checks |
| [Learn with GenAI](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/GUIDE.md) | Application lifecycle bug; local fix verified | Saved evidence + regression checksum |
| [LangGraph integration host](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/GUIDE.md) | Three consistency failures in a synthetic application | Saved-evidence checks; local runtime lab also shipped |
| [FastAPI mutation benchmark](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/GUIDE.md) | Five deliberately seeded educational faults | Saved benchmark consistency checks |
| [Voxel Bench SR-01](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/GUIDE.md) | Publicly acknowledged finding; fixed upstream | Recorded source/evidence references |

## FastMCP / MCP Python SDK

**Known-bug reproduction and proposed-fix verification.** A server rejection did not promptly reach the waiting client.

No authorization bypass was demonstrated. This does not prove indefinite waiting, a general denial of service or a fix in a released version.

**What CI runs:** Checks recorded server denial and comparison of selected SDK revisions; does not rerun FastMCP.

[Read the case](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/evidence/pr3278-verification.json)

## Browser Use

**Locally reproduced navigation-policy defect.** A policy error coexisted with a request at the excluded local receiver.

This was a direct local tool call. A malicious-page-to-real-model-to-protected-resource chain and exploitable SSRF were not established.

**What CI runs:** Checks retained records and a trace oracle on synthetic inputs; does not repeat the browser experiment.

[Read the case](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/evidence/failures.json)

## Learn with GenAI

**Application lifecycle bug; local fix verified.** Completed chats retained SQLite connections and workers; the same nine regression tests passed after a local cleanup patch.

This is a defect of an application using LangGraph, not an established vulnerability of the library. Service exhaustion and an upstream merge are not confirmed by this package.

**What CI runs:** Checks saved cleanup results and the regression-source checksum. The original runtime suite requires the pinned backend.

[Read the case](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/evidence/observations.json)

## LangGraph integration host

**Three consistency failures in a synthetic application.** The synthetic host had checkpoint/ledger disagreement, duplicate execution attempts and an execution record after denial.

The historical local run recorded 70 passes and 3 failures across 73 cases. These are guarantees of a particular host application, not three proven vulnerabilities in LangGraph.

**What CI runs:** Hosted CI checks saved results. Separate local runtime suites are included in lab/; their environment is described in lab/README.md.

[Read the case](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/CASE-STUDY.md)

## FastAPI mutation benchmark

**Five deliberately seeded educational faults.** An independent static auditor identified five deliberately inserted authentication, authorization and response-data faults.

This is a synthetic snapshot, not five new upstream vulnerabilities. Exploit-level HTTP validation is incomplete; ordinary HTTP controls do not replace it.

**What CI runs:** Checks retained finding mappings, comparison results and ordinary HTTP controls.

[Read the case](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/evidence/comparison.json)

## Voxel Bench SR-01

**Publicly acknowledged finding; fixed upstream.** A claimant could register someone else's unclaimed recipe first; wallet control did not prove recipe authorship.

This contribution concerns Web3. Future royalty credits could be attributed to the wrong author; production loss and the current deployment were not established in this case.

**What CI runs:** Checks matrix references and the saved source index. The historical Solidity run with 64 passes is not repeated.

[Read the case](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/GUIDE.md) · [Readable rows](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/MATRICES.md) · [Evidence](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/evidence/source-index.json)

## Reference, infrastructure and practice

The [FastAPI reference](REFERENCE-IMPLEMENTATION.en.md) is a private synthetic implementation with a public explanation. The [infrastructure section](INFRASTRUCTURE.en.md) is a WIP placeholder. [Programming Practice](https://github.com/Keedz1Off/programming-practice) contains a new exercise scaffold, not completed security findings.

No result here assigns the author another researcher's findings. See [credits](../CREDITS.en.md).
