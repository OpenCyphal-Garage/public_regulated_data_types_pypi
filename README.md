# public_regulated_data_types_pypi

The [OpenCyphal public regulated data types](https://github.com/OpenCyphal/public_regulated_data_types)
(`uavcan` and `reg` namespaces) compiled with [pycyphal](https://github.com/OpenCyphal/pycyphal),
so they can be added as a normal dependency to a Python project.

```sh
pip install public-regulated-data-types
# or in a uv project
uv add public-regulated-data-types
```

```python
import uavcan.node

print(uavcan.node.Heartbeat_1())
```

If you need your own (vendor specific) data types as well you don't need this package,
just compile everything yourself with `pycyphal.dsdl.compile_all()`.

## Using a specific version of the data types

By default the package is built from the latest `master` of `public_regulated_data_types`.
A different commit, tag or branch can be selected at build time with the `ref` config setting.
This only works when building from source, so the prebuilt wheel has to be skipped:

```sh
pip install public-regulated-data-types --no-binary public-regulated-data-types -C ref=<commit|tag|branch>
# or with uv
uv pip install public-regulated-data-types --no-binary public-regulated-data-types -C ref=<commit|tag|branch>
```

In a uv project the ref can be pinned in the `pyproject.toml`:

```toml
[project]
dependencies = ["public-regulated-data-types"]

[tool.uv]
no-binary-package = ["public-regulated-data-types"]
config-settings-package = { public-regulated-data-types = { ref = "<commit|tag|branch>" } }
```

## How it works

There is no python code in this repository. During the build `setup.py` downloads the
selected ref of `public_regulated_data_types` from GitHub and compiles it with
`pycyphal.dsdl.compile_all()` into the wheel. `_build/backend.py` is a thin wrapper around
the setuptools build backend which only takes care of the `ref` config setting.
The build therefore needs network access to github.com.
