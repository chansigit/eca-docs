# FAQ

## Does ECA-PP change my original data?

No. Every step reads its input and writes a separate output. The product keeps the authors'
metadata; QC columns it computes replace source columns of the same name, which are kept as
`<name>__original`. Everything it drops is listed in `result.json`.

## Can I give it a folder of H5AD files?

Not as one input: each run takes one file. See [Many datasets](many-datasets.md) for a loop
and for one cluster job per file.

## Why must `eca-pp run` get absolute paths?

So that the two steps, which write into subfolders of `OUT`, never depend on the directory
the command was started from. The single steps accept relative paths.

## My data is normalized. Can I still use it?

Usually. When no layer holds counts, ECA-PP recovers them with
[stancounts](https://github.com/chansigit/stancounts), from log-normalized values or from
linearly scaled ones (CPM, or counts divided by a size factor; since 0.6.8 also when the values
are moderate, as after `normalize_total` without a log; since 0.6.9 also when `normalize_total`
and `log1p` were applied twice). Data that cannot be taken back
to counts (values scaled to zero mean, for example) is rejected with the reason, rather than
treated as counts.

## The species could not be decided.

The run stops with exit code 3 and the evidence in `result.json`. Run it again with
`--species`, for example `--species mm`. `--llm` allows one model call to decide instead.

## Why are there so many all-zero genes?

Every product of a species has the same genes in the same order, so products can be combined
directly. Genes the source did not measure are all-zero columns with `var["in_source"]` False.
They take no space in the sparse matrix.

## What does `"missing"` in obs mean?

The source had an empty value there. ECA-PP writes `"missing"` in empty cells of text columns
so that such cells form a group of their own. Downstream tools that read ECA-PP products treat
it as missing.

## `batch` or `cell_type` is `null`. Did it fail?

No. `null` means no suitable column was found or the evidence was not enough, and
`warnings` says which. A batch with `correction: "unnecessary"` means the batches already mix
and correcting them is not needed. A batch you named with `--batch` can also end with
`"ineffective"` (Harmony converged but did not mix the batches) or `"not_converged"` (Harmony
did not converge in 100 iterations, or failed); the evidence says which. Neither calls
for correction.

## Do I need a model?

No. Standardize needs none, unless you allow one call for the species with `--llm`.
identify-columns uses one model call per run when a key is set, and rules based on column
names otherwise; the integration trials run either way.

## How do I report a problem?

Open an issue at [github.com/chansigit/eca-pp/issues](https://github.com/chansigit/eca-pp/issues)
with the `result.json` of the run.
