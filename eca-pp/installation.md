# Installation

## Requirements

- Linux on x86-64, with **glibc 2.39 or newer** (for example Ubuntu 24.04 or Debian 13).
- **Python 3.12.**
- CPUs only; no GPU is used.

The integration trials of `identify-columns` use our build of
[brisc](https://github.com/chansigit/brisc), a wheel made for CPython 3.12 and glibc 2.39, and our
[eca-harmony](https://github.com/chansigit/eca-harmony) for Harmony.
On an older system, such as a cluster running CentOS 7 or RHEL 8/9, install and run
ECA-PP inside a `python:3.12-slim` container (Docker or Apptainer).

## Install

Install release 0.6.6 from GitHub, preferably in a dedicated environment:

```bash
pip install \
  "stangene @ https://github.com/chansigit/stangene/archive/3a1e99813ce7ae4b25f045e2185d925ce3cf0b68.tar.gz" \
  "stancounts @ https://github.com/chansigit/stancounts/archive/cc24b86964d3858ee10c0231e0aeb5c547477f5f.tar.gz" \
  "eca-pp[probe,openai] @ https://github.com/chansigit/eca-pp/archive/refs/tags/v0.6.6.tar.gz" \
  --find-links https://github.com/chansigit/brisc/releases/expanded_assets/wheel-0.2.7.dev6-gf7b9812 \
  --find-links https://github.com/chansigit/eca-harmony/releases/expanded_assets/v0.2.2
```

- The first two lines install [stangene](https://github.com/chansigit/stangene), the gene-mapping
  library, and [stancounts](https://github.com/chansigit/stancounts), which recovers counts from
  normalized data, at the commits this release was tested with. PyPI does not have these
  versions, so they come from GitHub.
- The two `--find-links` are where pip finds the brisc and eca-harmony builds. Without them the
  install fails.

Check the installation:

```bash
eca-pp run --help
```

## Extras

| Extra | What it adds | Needed for |
| --- | --- | --- |
| `probe` | scanpy, brisc, eca-harmony, numba, scikit-learn | the integration trials of `identify-columns` and `integration-probe` |
| `openai` | OpenAI Agents SDK | the default model backend of `identify-columns` |
| `claude` | Claude Agent SDK | the Claude backend (`HARNESS=claude`) |
| `llm` | DeepSeek harness SDK | the DeepSeek backend (`HARNESS=deepseek`) |

Everything else (standardize, subset) needs no extra. A model is optional: without one,
`identify-columns` decides by built-in rules and still runs its trials. See
[Choosing a model](identify-columns.md#choosing-a-model).

## From a clone

To work on ECA-PP itself:

```bash
git clone https://github.com/chansigit/eca-pp && cd eca-pp
pip install \
  "stangene @ https://github.com/chansigit/stangene/archive/3a1e99813ce7ae4b25f045e2185d925ce3cf0b68.tar.gz" \
  "stancounts @ https://github.com/chansigit/stancounts/archive/cc24b86964d3858ee10c0231e0aeb5c547477f5f.tar.gz" \
  ".[probe,openai,test]" \
  --find-links https://github.com/chansigit/brisc/releases/expanded_assets/wheel-0.2.7.dev6-gf7b9812 \
  --find-links https://github.com/chansigit/eca-harmony/releases/expanded_assets/v0.2.2
pytest tests -q
```
