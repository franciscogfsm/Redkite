#!/usr/bin/env bash
set -euo pipefail

tag=${GITHUB_REF_NAME:?}
version=${tag#v}
# Stamp the entire workspace so uv resolves the three distributions in lockstep.
sed -i 's/^version = "[^"]*"/version = "'"$version"'"/' \
    pyproject.toml \
    packages/redkite-core/pyproject.toml \
    packages/redkite/pyproject.toml \
    packages/redkite-sdk/pyproject.toml
sed -i 's/"redkite-core"/"redkite-core=='"$version"'"/' \
    packages/redkite/pyproject.toml \
    packages/redkite-sdk/pyproject.toml
sed -i 's/"redkite"/"redkite=='"$version"'"/' \
    packages/redkite-sdk/pyproject.toml
