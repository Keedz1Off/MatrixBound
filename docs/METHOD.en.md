# How MatrixBound works

[Русский](METHOD.md) · **English**

[Home](../README.en.md) · [Русский гид](START-RU.md) · [One complete example](BURGER.en.md)

MatrixBound connects an application's intended behavior to code, a controlled experiment, an independent observation and a repeatable assertion. The matrix is the record of that connection.

## 1. Understand one operation

Choose a concrete action: read a document, navigate to a website, approve a tool call, or finish a streaming request. Record the target revision and the tested configuration. Trace the relevant code instead of assuming a framework's name tells you where enforcement happens.

## 2. Identify the boundary

A boundary is a transition where authority, trust or ownership changes. Examples include a model proposal entering a tool dispatcher, a user selecting another user's record, or an HTTP rejection returning to a waiting caller.

An architecture diagram shows the components involved. A boundary graph helps find their checks. Neither diagram, by itself, demonstrates an attack.

## 3. Write an observable invariant

An invariant is a rule that must hold in the stated situation. Prefer a claim with a measurable consequence:

- A request from a nonowner cannot read or change the note.
- A denied action leaves zero execution records.
- A server rejection reaches the waiting caller within the test's explicit bound.
- Finishing a request releases the connection it owns.

Write why the rule belongs to this application. Some rules come from its documented contract; others are a chosen deployment policy. Keep that distinction in the row.

## 4. Design controls and an attempted violation

First establish that the permitted action can work in the fixture. Then change one relevant condition: owner, tenant, token state, destination, input, timing or failure point. Define the expected observation before running the case.

A negative scenario can pass: it passes when the forbidden effect is correctly prevented. Its existence does not imply a vulnerability. A deliberately broken implementation is a separate calibration: it checks whether the assertion can notice that particular fault.

## 5. Run and observe

Use owned test systems and synthetic identities, files and secrets. Collect observations at the boundary being claimed. Check actual database rows, receiver requests, execution counts, errors or resource lifetimes rather than relying only on the model's words.

For example, an HTTP 404 can coexist with an unauthorized write. Inspecting the stored note detects a failure that a status-only check misses.

## 6. Let the oracle decide

The oracle is the logic that compares observations with the expected rule. It may inspect multiple signals. AI can suggest a hypothesis or help implement a scenario, but its confidence is not a measurement and it cannot certify its own assertion.

A failed assertion is a candidate violation. Check the fixture, repeat the case, compare controls and investigate the cause before classifying it. A failure caused by the harness is not automatically a target bug.

## 7. Record the result precisely

Keep the tested version, configuration, scenario, oracle, observation, evidence references and remaining limits together. Distinguish:

- an original reported finding;
- a reproduction of a known bug;
- verification of a proposed or local fix;
- a deliberately seeded educational fault;
- a source-level observation that has not been exercised at runtime.

See the [case catalog](CASES.en.md). A local fix is not an upstream merge or a verified deployed release.

## 8. Repeat the applicable checks in CI

There are different workflows in the linked projects:

| Workflow | What a passing run establishes |
| --- | --- |
| Runtime regression | The current tested implementation satisfied the executed assertions in that environment. |
| Saved-evidence check | The committed records satisfy the consistency checks; it does not rerun their original target. |
| Oracle calibration | The check detected a specified deliberately introduced fault. |
| Documentation check | The documents, generated views and references meet the checked structural rules. |

The private FastAPI reference implementation also checks review records bound to changed code hashes and registered scenarios. A human judges whether coverage is meaningful; the gate checks the recorded decisions and references. All registered scenarios run. Change-based selective execution is still planned. [Reference implementation summary](REFERENCE-IMPLEMENTATION.en.md).

## Scanners and MatrixBound

Garak's probes and detectors test unwanted behavior of models and applications. Static analyzers can identify suspicious source patterns. These are useful sources of candidates and test inputs. See [garak's own description](https://github.com/NVIDIA/garak#how-garak-works).

MatrixBound organizes application-specific obligations and evidence. For an agent with tools, it can connect a proposed action to the permission check, the actual side effect and a regression assertion. A general probe's result and an application's state assertion answer different questions; both can belong in one assessment.

This portfolio does not establish that MatrixBound outperforms garak or any other scanner. That would require a controlled comparison with the same targets, configurations, budget and independently assessed outcomes, including false positives and missed violations.

## Limits

A rule that was never specified can remain untested. A wrong oracle can approve a wrong result. Synthetic fixtures may not reproduce production behavior. A structural tool-permission check does not demonstrate that a real model resists every prompt injection or jailbreak. Record these limits where the result is shown.

The method draws on established testing and security practices. [Credits](../CREDITS.en.md) identifies the portfolio's influences and the role of AI assistance.
