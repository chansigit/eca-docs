# Quickstart

## One command

```bash
eca-pp run /data/study.h5ad -o /data/study-eca-pp
```

`eca-pp run` standardizes the file, then identifies its batch and cell-type columns.
`IN` and `OUT` must be absolute paths. A dataset of 160,000 cells takes about two and a
half minutes on a 16-core node. Give it memory of about 16 GB plus 0.12 GB per million
non-zero values of the expression matrix, and at least 32 GB.

It writes:

```text
/data/study-eca-pp/
  standardize/
    standardized.h5ad      the standardized data
    merged_genes.csv.gz    features that were summed into one gene
    result.json            what standardize did and decided
  identify_columns/
    result.json            the batch and cell-type columns, with their evidence
    trial_1/ ...           one folder per integration trial
    batch.tsv, library.tsv only when a column was derived from the cell names
```

The second step runs only when the first one succeeds (exit code 0). When standardize
stops, `eca-pp run` stops with the same exit code.

## Check the outcome

```bash
python -c "import json,sys; r=json.load(open(sys.argv[1])); print(r['status'], r['reasons'])" \
  /data/study-eca-pp/standardize/result.json
```

`ok` means done; `needs_review` with exit code 0 means done, with something worth a look,
explained in `reasons`. [Reading the results](results.md) has every case.

The columns that `identify-columns` chose:

```bash
python -c "import json,sys; print(json.dumps(json.load(open(sys.argv[1]))['columns'], indent=1))" \
  /data/study-eca-pp/identify_columns/result.json
```

```json
{
 "batch": {"value": "sample.source", "kind": "existing", "correction": "recommended", "...": "..."},
 "cell_type": {"value": "cell.type", "kind": "existing", "...": "..."},
 "organ": null,
 "library": {"value": ".../identify_columns/library.tsv", "kind": "derived", "...": "..."},
 "sample": null
}
```

## Open the product

```python
import anndata as ad

a = ad.read_h5ad("/data/study-eca-pp/standardize/standardized.h5ad")
a.X            # integer counts, sparse (CSR, uint32)
a.var_names    # gene symbols: the species' fixed gene list
a.obs[["total_counts", "n_genes_by_counts", "pct_counts_mt", "pct_counts_hb"]]
```

X holds the raw counts and nothing else; compute normalized values yourself when you
need them, for example `scanpy.pp.normalize_total` then `scanpy.pp.log1p`.

## One step at a time

```bash
eca-pp standardize      /data/study.h5ad -o /data/study-eca-pp/standardize
eca-pp identify-columns /data/study-eca-pp/standardize/standardized.h5ad -o /data/study-eca-pp/identify_columns
```

The single steps also accept relative paths. Their options are described in
[standardize](standardize.md) and [identify-columns](identify-columns.md); `eca-pp run` takes
the options of both.
