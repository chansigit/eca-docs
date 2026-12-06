# Installation

## Requirements

- Linux on x86-64 with AVX2 and FMA (x86-64-v3: Intel Haswell, AMD Zen or newer), with
  **glibc 2.34 or newer** (for example RHEL 9, Ubuntu 22.04 or Debian 12).
- **Python 3.11 or newer.**
- CPUs only; no GPU is used.

The integration trials of `identify-columns` use our
[eca-pca](https://github.com/chansigit/eca-pca) for PCA (since 0.6.11; brisc before) and our
[eca-harmony](https://github.com/chansigit/eca-harmony) for Harmony.
On an older system, such as a cluster running CentOS 7 or RHEL 8, install and run
ECA-PP inside a `python:3.12-slim` container (Docker or Apptainer).

## Install

Install release 0.6.11 from GitHub, preferably in a dedicated environment:

```bash
pip install \
  "eca-pp[probe,openai] @ https://github.com/chansigit/eca-pp/releases/download/v0.6.11/eca_pp-0.6.11-py3-none-any.whl" \
  --find-links https://github.com/chansigit/eca-pca/releases/expanded_assets/v0.1.1 \
  --find-links https://github.com/chansigit/eca-harmony/releases/expanded_assets/v0.2.4
```

- [stangene](https://github.com/chansigit/stangene), the gene-mapping library, and
  [stancounts](https://github.com/chansigit/stancounts), which recovers counts from normalized
  data, come from PyPI (stangene 0.6.0, stancounts 0.3.2 or later).
- The two `--find-links` are where pip finds the eca-pca and eca-harmony builds. Without them the
  install fails.

Check the installation:

```bash
eca-pp run --help
```

## Extras

| Extra | What it adds | Needed for |
| --- | --- | --- |
| `probe` | scanpy, eca-pca, eca-harmony, numba, scikit-learn | the integration trials of `identify-columns` and `integration-probe` |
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
pip install ".[probe,openai,test]" \
  --find-links https://github.com/chansigit/eca-pca/releases/expanded_assets/v0.1.1 \
  --find-links https://github.com/chansigit/eca-harmony/releases/expanded_assets/v0.2.4
pytest tests -q
```
