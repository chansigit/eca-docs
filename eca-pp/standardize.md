# standardize

```bash
eca-pp standardize SRC.h5ad -o OUTDIR [options]
```

Turns one H5AD file into the standard form and writes `OUTDIR/standardized.h5ad`,
`OUTDIR/merged_genes.csv.gz` and `OUTDIR/result.json`. It makes no network call unless
you allow one with `--llm`.

## What it does

1. **Checks the input**: the file is a valid H5AD, and it has at least `--min-cells` cells.
   A file that fails is rejected in milliseconds, before it is loaded.
2. **Uses `.raw` when it holds more genes.** Analysis pipelines often keep only a few thousand
   variable genes in `X` and the whole transcriptome in `.raw`; standardize then works on
   `.raw`. `--no-raw-expand` turns this off.
3. **Finds the counts.** It looks for a layer of whole numbers (by name, and by checking that
   `log1p(normalize_total(layer))` reproduces `X`), uses `X` when `X` holds counts, and
   otherwise recovers the counts from normalized values with
   [stancounts](https://github.com/chansigit/stancounts). When the choice is unclear it stops
   with exit code 3 and lists every layer; run again with `--counts-layer NAME`.
4. **Checks the size again** on the true counts: at least `--min-cells` cells and
   `--min-genes` detected genes (a gene with a non-zero count in at least one cell).
   These are dataset-level thresholds, not per-cell ones.
5. **Decides the species.** In this order: `--species`; inference from the gene names
   (Ensembl prefixes, mitochondrial naming, overlap with each species' gene list); one model
   call, only with `--llm`. If none decides, it stops with exit code 3: run again with `--species`.
6. **Maps the gene names** with [stangene](https://github.com/chansigit/stangene), then sums the
   features of one gene and lays the genes on the species' fixed gene list (see below).
7. **Computes QC** on the final genes: `total_counts`, `n_genes_by_counts`, `pct_counts_mt`,
   `pct_counts_hb`. Source columns with the same names are kept as `<name>__original`.
8. **Writes the product** in compressed form, keeping only `X` (the counts), `obs`, `var` and
   the scalar entries of `uns`.

## Gene names

Each feature is matched by Ensembl ID, then by approved symbol, by alias or previous symbol,
and by a name an earlier GENCODE release gave to a single gene (`RP11-532N4.2` →
`TRDN-AS1`). Features that match no gene are dropped; `--keep-unmapped` keeps them under their
own names after the fixed gene list.

Features of the same gene are summed. `merged_genes.csv.gz` lists each such gene with its
source features, and `var["n_source_features"]` counts them.

The genes are the species' whole reference list, in a fixed order, for every product of the
species: a gene the source did not measure is an all-zero column with `var["in_source"]`
False. "Not measured" is not "measured as zero".

When more than 30 % of the features map to no gene, the result is flagged `needs_review`:
this usually means a wrong species or a feature table that is not genes. It is not flagged
when more than half of the unmapped names are placeholders: clone-based names
(`AC013461.1`), duplicate names with a numeric suffix (`CCDC7.1`, `MIR222HG-1`), or bare
Ensembl IDs of the species' own genes. An old or unnamed annotation produces many of these.

## obs columns

The authors' columns keep their values, with three changes:

- a column whose every value is missing is dropped;
- a column identical to an earlier column is dropped (the earlier one stays); constant
  columns always stay;
- in every text column, empty values (NaN, empty text) become `"missing"`, so that cells
  without a batch or donor still form a group. Spellings such as `"NA"` stay as written.

Each change is listed in `result.json` (`metrics.dropped`, `metrics.obs_empty_filled`).

## Options

| Option | Default | Effect |
| --- | --- | --- |
| `--species CODE` | inferred | `hs` human, `mm` mouse, `rn` rat, `dr` zebrafish, `dm` fruit fly, `ce` C. elegans, `cyno` cynomolgus, `rhesus`, `marmoset`, `lemur` mouse lemur; full names work too |
| `--counts-layer NAME` | inferred | use this layer as the counts |
| `--min-cells N` | 100 | reject a dataset with fewer cells |
| `--min-genes N` | 5000 | reject a dataset with fewer detected genes |
| `--no-ncell-ngene-gate` | off | do not reject on the two thresholds above (they are still measured) |
| `--keep-unmapped` | off | keep features that map to no gene |
| `--no-raw-expand` | off | do not switch to `.raw` |
| `--llm` | off | allow one model call when the species cannot be inferred |

## Exit codes

0 `ok` or `needs_review` (product written) · 3 `needs_review`, a decision is needed (no
product) · 2 `rejected` · 1 `error`. See [Reading the results](results.md).
