# ECA-RSI

**Recursive Self-Improvement for an Ensemble Cell Atlas.**

ECA-RSI turns published single-cell RNA-seq datasets into curated, reviewable atlas
releases. It works in two stages:

| Stage | What it does |
| --- | --- |
| [ECA-PP](eca-pp/index.md) | Prepares each dataset as its authors published it: recovers the raw counts, maps the gene names onto a fixed gene list for the species, computes quality-control measurements and identifies the batch and cell-type columns. |
| ECA-RSI | Starts from ECA-PP products. Runs per-sample QC and clustering, then repeats cross-sample integration, annotation and lineage-level refinement on the surviving cells until the number of cells a round removes falls below a threshold. Host code checks every decision before it is applied, and every removed cell is accounted for. |

These pages are usage guides. The ECA-RSI guide will follow; until then, see the
[ECA-RSI repository](https://github.com/chansigit/eca-rsi).

```{toctree}
:maxdepth: 2

eca-pp/index
```
