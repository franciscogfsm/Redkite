# redkite-sdk

The Redkite plugin author entrypoint. Re-exports the `redkite-core`
contracts, ships pytest fixtures, and provides a scaffolding CLI for
creating new plugin packages.

A complete plugin can be written importing only from `redkite_sdk`:
no underscore-prefixed framework internals required.

See the umbrella [`README.md`](../../README.md) and the design spec at
[current extension contract](../../docs/design/extension-contract.md).

## Install

```bash
pip install redkite-sdk
```

For test fixtures and scaffolding:

```bash
pip install "redkite-sdk[testing]"      # FakeBackend / FakeLLM
pip install "redkite-sdk[fixtures]"     # live framework-backed fixtures
```
