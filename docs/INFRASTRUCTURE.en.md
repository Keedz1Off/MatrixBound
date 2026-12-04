# Infrastructure / DevSecOps

[Русский](INFRASTRUCTURE.md) · **English**

[Home](../README.en.md) · [How the areas fit](AREAS.en.md) · [Programming Practice](https://github.com/Keedz1Off/programming-practice)

**Status: learning plan. Infrastructure exercises are not implemented in the lab snapshot reviewed on 2026-12-04.**

This section reserves a clear place for the environment that runs AI agents. The private `ai-agent-infrastructure-lab` retains its existing visibility. Its graph indexes planned learning areas and is not evidence that these protections have been tested.

| Planned area | What to learn | Example observation |
| --- | --- | --- |
| Execution isolation | Linux processes, Docker users, mounts and permissions | The workload can access its designated data and cannot read the excluded fixture. |
| Tool permissions | Trusted identity and least privilege | A denied tool request creates no effect. |
| Network access | Ports, service networks and allowed destinations | The excluded local receiver records zero requests. |
| Secrets | Where credentials enter a service and how they are scoped | Dummy credentials stay outside model context and reports. |
| User data isolation | Ownership and tenant boundaries | User A cannot read user B's fixture. |
| Resource limits | CPU, memory, deadlines and cleanup | A bounded exercise terminates and releases its owned resources. |

## Where Terraform fits

Terraform describes and manages infrastructure resources such as networks, machines and access policies. Docker runs applications in containers. A Python test checks a stated property. CI executes the configured checks; a delivery step may deploy a tested version to a named environment.

The current portfolio's optional “CD demo” bundles reports, a source commit and a checksum. It does not deploy an application. A deployment exercise will be documented here when implemented and tested.

## First practical sequence

1. Understand a small service's request, process and logs.
2. Run it in Docker and inspect its files, network and identity.
3. Write a normal and a forbidden-action test against the running fixture.
4. Run those checks in CI.
5. Add Terraform resources and checks once their actual effects are understood.

Existing application CI is documented separately in the [reference implementation summary](REFERENCE-IMPLEMENTATION.en.md). Planned infrastructure is not added to its measured coverage.
