# Reference implementation: the FastAPI notes lab

[Русский](REFERENCE-IMPLEMENTATION.md) · **English**

[Home](../README.en.md) · [Main method](METHOD.en.md) · [Cases](CASES.en.md)

The private `appsec-boundary-workflow` repository implements an application-level example. This public page summarizes the behavior already described in Stefan's portfolio; it does not expose the private source or change repository access.

## What it checks

A synthetic FastAPI notes application receives in-process requests from test fixtures. Its matrices cover identity, ownership, input shape and token revocation. A rejected edit must preserve the stored note, even if an error response is returned.

The documented hosted workflow includes:

1. Comparison of changed Python application symbols with the event base.
2. Human coverage decisions tied to exact before/after code hashes and scenario IDs.
3. Catalog checks binding routes to registered matrices and scenarios.
4. Execution of all registered API scenarios against a fresh synthetic app.
5. Oracle calibration using two deliberate fault modes.
6. One local Semgrep rule and collected reports.

The portfolio's reviewed documentation records 33 pipeline regression tests and 14 API scenarios. These are documented results of that implementation, not test counts for MatrixBound as a whole. A fresh hosted execution is required to make a new runtime claim.

## What the change gate can establish

It checks that decisions reference the relevant code hashes and real scenario IDs. It can reject missing or stale review records. A human still judges whether the selected tests meaningfully cover a change. Every registered scenario runs; automatic selective execution from changed functions is planned.

## What the delivery demo does

After a passing manual run, it packages verified reports, the source commit and a checksum. The current documented demo does not deploy an application. Docker is an optional local execution path.

This reference belongs under **implementations of the method**. The separate [Infrastructure / DevSecOps section](INFRASTRUCTURE.en.md) is a WIP placeholder for future environment-level practice.
