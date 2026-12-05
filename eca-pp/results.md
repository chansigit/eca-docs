# Reading the results

Every step writes `result.json` in its output folder, also when it fails, and ends with
an exit code. Read the status first, then the reasons.

## Status and exit code

| `status` | Exit code | Meaning | What to do |
| --- | --- | --- | --- |
| `ok` | 0 | Done. | Use the output. |
| `needs_review` | 0 | Done, but something deserves a look. | Read `reasons`; the output is usable. |
| `needs_review` | 3 | Stopped before writing a product: a decision is needed, such as the species or which layer holds the counts. | Read `reasons`, decide, and run again with `--species` or `--counts-layer`. |
| `rejected` | 2 | The data cannot be used: too few cells or genes, no recoverable counts, not a valid H5AD. | Skip it; running again will not help. |
| `error` | 1 | Something went wrong: input/output, memory, a bug. | Look at the log; running again may help. |

`rejected_at` says where a rejection happened: `input`, `pre_gate`, `counts_recovery` or
`final_gate`.

## Fields every result has

| Field | Contents |
| --- | --- |
| `step`, `step_version` | which step and which ECA-PP version wrote it |
| `status`, `reasons`, `exit_code` | the outcome |
| `src`, `params` | the input and the options it ran with |
| `output` | the file it wrote |
| `species` | the species, and how it was decided (`source`: `cli`, `inferred` or `llm`) |
| `metrics` | numbers measured on the way, and `timings` in seconds |

## What to look at after standardize

- `metrics.n_cells`, `metrics.n_genes_detected`: the size of the product.
- `metrics.counts_source`: where the counts came from: `layer:<name>`, `X`, `raw`, or
  `recovered` (computed back from normalized values by stancounts).
- `metrics.harmonization`: how the gene names mapped. `genes_dropped_frac` is the share of
  features that mapped to no gene; above 30 % the result is flagged `needs_review`, unless
  most of them are placeholder names (see [standardize](standardize.md#gene-names)).
- `metrics.qc`: medians of the QC measurements, and how many mitochondrial and hemoglobin
  genes were found.
- `metrics.dropped`: what the product does not carry from the source: other layers,
  embeddings, graphs, empty or duplicate obs columns.
- `metrics.obs_empty_filled`: how many empty values each text column had, now `"missing"`.

## What to look at after identify-columns

- `columns.batch`: the batch column (`value`), whether it came from obs or was derived from
  the cell names (`kind`), and whether correcting it helps (`correction`: `recommended` or
  `unnecessary`; for a batch named with `--batch`, also `ineffective` or `not_converged`, see
  [identify-columns](identify-columns.md)). Correct the batch only when it is `recommended`. `null` means no batch structure was found or the evidence was not enough;
  that is a result, not an error.
- `columns.cell_type`: the authors' cell-type column, or `null`.
- `columns.organ`, `columns.library`, `columns.sample`: the organ or tissue column, the
  sequencing library, and the experimental sample, when found.
- `sample_unit`: the unit to run per-sample QC on: `library`, `sample`, `batch`, `whole`
  (the whole dataset is one sample) or `stop` (none can be told; see
  [identify-columns](identify-columns.md#samples-and-libraries)).
- `warnings`: structured notes, for example `agent_unavailable` when no model was used.
- `trials`: each integration trial with its measurements and verdict.

## The product

`standardized.h5ad` is an ordinary AnnData file:

| Part | Contents |
| --- | --- |
| `X` | the raw counts, integers (sparse CSR, uint32); the only matrix |
| `var_names` | gene symbols, the species' fixed gene list in a fixed order (human 44,994 genes, mouse 100,508) |
| `var` | `gene_id_harmonized` (Ensembl ID), `in_source` (False for a gene the source did not have: an all-zero column), `n_source_features`, `original_feature_name` and the mapping details |
| `obs` | the authors' columns, plus `total_counts`, `n_genes_by_counts`, `pct_counts_mt`, `pct_counts_hb` |
| `uns` | the authors' scalar and text entries, and `eca_pp_standardize`, the record of this run |

Two products of the same species with the same `uns["eca_pp_standardize"]["gene_space_sha256"]`
have the same genes in the same order and can be concatenated directly.
