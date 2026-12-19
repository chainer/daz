# daz : Denormals are zeros
The tool to change the CPU flag about denormals number.

[![pypi](https://img.shields.io/pypi/v/daz.svg)](https://pypi.python.org/pypi/daz)
[![GitHub license](https://img.shields.io/github/license/chainer/daz.svg)](https://github.com/chainer/daz)
[![CI](https://github.com/chainer/daz/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/chainer/daz/actions/workflows/ci.yml)


# Usage

```python
import daz

# On ARM64 (including Apple Silicon), the default mode links both controls.
# Call daz.unset_daz() and daz.unset_ftz() to preserve subnormal numbers.
# The following calls enable flushing on the current thread.
daz.set_ftz()
daz.set_daz()
```
