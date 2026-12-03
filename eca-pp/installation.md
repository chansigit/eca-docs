# Installation

## Requirements

- Linux on x86-64, with **glibc 2.39 or newer** (for example Ubuntu 24.04 or Debian 13).
- **Python 3.12.**
- CPUs only; no GPU is used.

The integration trials of `identify-columns` use our build of
[brisc](https://github.com/chansigit/brisc), a wheel made for CPython 3.12 and glibc 2.39.
On an older system, such as a cluster running CentOS 7 or RHEL 8/9, install and run
ECA-PP inside a `python:3.12-slim` container (Docker or Apptainer).

## Install

Install release 0.6.1 from GitHub, preferably in a dedicated environment:

```bash
pip install \
  "stangene @ https://github.com/chansigit/stangene/archive/df3344821f822f51d0847e697c5a086975d24695.tar.gz" \
  "eca-pp[probe,openai] @ https://github.com/chansigit/eca-pp/archive/refs/tags/v0.6.1.tar.gz" \
  --find-links https://github.com/chansigit/brisc/releases/expanded_assets/wheel-0.2.7.dev6-gf7b9812
```

- The first line installs [stangene](https://github.com/chansigit/stangene) 0.6, the gene-mapping
  library. It is not on PyPI yet, so it comes from GitHub.
- `--find-links` is where pip finds the brisc build. Without it the install fails.
- [stancounts](https://github.com/chansigit/stancounts), which recovers counts from normalized
  data, comes from PyPI on its own.

Check the installation:

```bash
eca-pp run --help
```

## Extras

| Extra | What it adds | Needed for |
| --- | --- | --- |
| `probe` | scanpy, brisc, harmonypy | the integration trials of `identify-columns` and `integration-probe` |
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
  "stangene @ https://github.com/chansigit/stangene/archive/df3344821f822f51d0847e697c5a086975d24695.tar.gz" \
  ".[probe,openai,test]" \
  --find-links https://github.com/chansigit/brisc/releases/expanded_assets/wheel-0.2.7.dev6-gf7b9812
pytest tests -q
```
