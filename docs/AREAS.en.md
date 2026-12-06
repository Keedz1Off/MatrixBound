# MatrixBound by area

[Русский](AREAS.md) · **English** · [Home](../README.en.md)

The method stays the same: define a rule, try normal and negative scenarios, observe the actual effects and keep a regression check. The target and oracle change by area.

<a id="programming-practice"></a>
## 1. Programming Practice

**Purpose:** my practice writing Python tests for security rules. The repository currently contains exercise scaffolding.

**Workflow:** rule → test inputs and expected result → Python / pytest assertions → run → inspect failures → regression.

Example: a permitted tool name is accepted; an unknown name is rejected. Check both the returned result and whether the operation ran.

[Practice repository](https://github.com/Keedz1Off/programming-practice)

<a id="cloud-security-devsecops"></a>
## 2. Cloud Security / DevSecOps

**Status:** documented adaptation; implementation planned. Infrastructure Lab still contains only its README placeholder.

**Workflow:** infrastructure config and change plan → IAM / network / secret invariants → plan checks → sandbox runtime tests → compare actual access and state → evidence → CI gate.

**Network Security example:** an allowed workload reaches the test service; a blocked workload must not deliver an application request. Compare the client's connection result with the test receiver's log.

A Terraform plan previews changes; it does not apply them. Plan checks and runtime checks answer different questions. [Terraform documentation](https://developer.hashicorp.com/terraform/cli/commands/plan).

[Lab status](INFRASTRUCTURE.en.md)

<a id="appsec-ai-agent-security"></a>
## 3. AppSec / AI-agent Security

**Status:** published case studies and a private FastAPI reference.

**Workflow:** application / tool boundary → authorization or state invariant → normal and negative scenarios → execute the scoped case → observe response and side effects → oracle → evidence → regression.

**Example:** the owner reads their record; another user is denied without receiving its contents. For an agent tool, also check whether a denied call still caused an operation.

[Cases and results](CASES.en.md) · [FastAPI reference](REFERENCE-IMPLEMENTATION.en.md)

Each case states whether its CI runs application code, a synthetic model or checks saved evidence. The Cloud workflow above is a planned application, not a completed cloud test.
