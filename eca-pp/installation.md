# Installation

## Requirements

- Linux on x86-64 with AVX2 and FMA (x86-64-v3: Intel Haswell, AMD Zen or newer), with
  **glibc 2.34 or newer** (for example RHEL 9, Ubuntu 22.04 or Debian 12).
- **Python 3.11 or newer.**
- CPUs only; no GPU is used.

The integration trials of `identify-columns` use our
[eca-pca](https://github.com/chansigit/eca-pca) for PCA (since 0.6.11; brisc before) and our
[eca-harmony](https://github.com/chansigit/eca-harmony) for Harmony, and our
[eca-neighbors](https://github.com/chansigit/eca-neighbors) for the neighbours of iLISI (since 0.6.13; scikit-learn before).
On an older system, such as a cluster running CentOS 7 or RHEL 8, install and run
ECA-PP inside a `python:3.12-slim` container (Docker or Apptainer).

## Install

Install release 0.6.14 from GitHub, preferably in a dedicated environment:

```bash
pip install \
  "eca-pp[probe,openai] @ https://github.com/chansigit/eca-pp/releases/download/v0.6.14/eca_pp-0.6.14-py3-none-any.whl" \
  --find-links https://github.com/chansigit/eca-pca/releases/expanded_assets/v0.1.4
```

- [stangene](https://github.com/chansigit/stangene), the gene-mapping library, and
  [stancounts](https://github.com/chansigit/stancounts), which recovers counts from normalized
  data, come from PyPI (stangene 0.6.0, stancounts 0.3.2 or later).
- eca-harmony and eca-neighbors come from PyPI too (since 0.6.13).
- The `--find-links` is where pip finds the eca-pca build. Without it the install fails.

Check the installation:

```bash
eca-pp run --help
```

## Extras

| Extra | What it adds | Needed for |
| --- | --- | --- |
| `probe` | scanpy, eca-pca, eca-harmony, eca-neighbors, numba | the integration trials of `identify-columns` and `integration-probe` |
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
  --find-links https://github.com/chansigit/eca-pca/releases/expanded_assets/v0.1.4
pytest tests -q
```
