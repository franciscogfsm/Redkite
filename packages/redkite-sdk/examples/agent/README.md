# redkite-example-agent

A Redkite plugin (agent) scaffolded by ``redkite-sdk plugin new``.

## Build + install

```bash
uv build
pip install dist/*.whl
```

After install, the framework's plugin loader discovers this contribution
via the ``redkite.agents`` entry-point group.

## Test

```bash
pip install redkite-sdk[testing]
pytest
```

Use ``redkite_sdk.testing.FakeBackend`` / ``FakeLLM`` / ``FakeSandbox``
to write hermetic tests that don't need a live framework.
