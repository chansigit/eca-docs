# subset and integration-probe

## subset

```bash
eca-pp subset PRODUCT -o OUTDIR [--obs COL=VALUE ...] [--min-genes N] [--min-counts N]
```

Takes some of the cells of a standardized product and writes them in the same standard form:
`OUTDIR/standardized.h5ad`, `OUTDIR/result.json` and `OUTDIR/dropped_cells.csv.gz`. Use it
whenever one product is derived from another, so the result stays a valid product.

`PRODUCT` is the output folder of standardize (or of an earlier subset) or the
`standardized.h5ad` in it. Its `result.json` must say `ok` or `needs_review`, and it must be
a product of ECA-PP 0.6 or later.

| Option | Keeps a cell when |
| --- | --- |
| `--obs COL=VALUE` | its obs `COL` equals `VALUE`; repeat the option to require several |
| `--min-genes N` | it has more than `N` detected genes |
| `--min-counts N` | it has more than `N` counts in total |

The counts of the kept cells and all genes stay as they were; the four QC columns are
computed again on the subset, and the size thresholds of the source run are checked again.
`dropped_cells.csv.gz` lists each dropped cell with the reason. `result.json` records the
source and the filters under `derived_from`.

```bash
eca-pp subset /data/atlas-eca-pp/standardize -o /data/atlas-heart --obs tissue=heart --min-genes 200
```

## integration-probe

```bash
eca-pp integration-probe STANDARDIZED.h5ad --batch-col SPEC -o OUTDIR [--n-cells N] [--n-hvg N] [--seed N]
```

Runs one integration trial for a batch column of your choice, the same trial
`identify-columns` runs: a subsample keeping every batch, variable genes, PCA, Harmony on the
batch column, and iLISI before and after. Use it to check a batch choice yourself; it is not
an integration of the dataset. PCA (eca-pca; brisc before 0.6.11), Harmony (eca-harmony) and iLISI (its neighbours by eca-neighbors since 0.6.13) use every CPU the
process may use, in a Slurm job the CPUs of the job; on CPUs busy with other work Harmony
slows down sharply.

`--batch-col` takes an obs column name, or a TSV file of `cell_id<TAB>value` (such as the
`batch.tsv` of identify-columns). `OUTDIR/result.json` holds the measurements: iLISI before and
after (raw and normalized), whether Harmony converged and in how many iterations
(`harmony_iterations` of at most `harmony_max_iterations`, 100 since 0.6.7), the number of batches, the timings, the
number of CPUs used (`metrics.threads`) and the versions of the PCA, Harmony and neighbour libraries (`metrics.engine`).
A Harmony run that does not converge is a valid observation, not an error. A column that
cannot be tested (a single batch left in the subsample, fewer than 300 cells) is rejected
with exit code 2 and the reason.
