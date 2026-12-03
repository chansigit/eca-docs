# Many datasets

Each ECA-PP run takes one H5AD file. To process a folder of them, run once per file.

## In one session

```bash
for f in /data/collection/*.h5ad; do
  eca-pp run "$f" -o "/data/collection-eca-pp/$(basename "$f" .h5ad)"
done
```

## One cluster job per file

On a cluster, submit one job per file so that the files run side by side. A Slurm example:

```bash
mkdir -p /data/collection-eca-pp/jobs
for f in /data/collection/*.h5ad; do
  name=$(basename "$f" .h5ad)
  out=/data/collection-eca-pp/$name
  mkdir -p "$out"
  cat > "/data/collection-eca-pp/jobs/$name.sbatch" <<EOF
#!/bin/bash
#SBATCH -J eca-pp-$name
#SBATCH -t 04:00:00
#SBATCH -c 8
#SBATCH --mem=64G
#SBATCH -o $out/slurm-%j.log
eca-pp run "$f" -o "$out"
EOF
  sbatch "/data/collection-eca-pp/jobs/$name.sbatch"
done
```

A job inherits the environment it is submitted from, including `eca-pp` on the `PATH` and
`ARK_API_KEY`.

**Memory**: about 16 GB plus 0.12 GB per million non-zero values of the matrix (count both `X`
and the counts layer if the file has both), at least 32 GB. **CPUs**: 8 are enough; more help
the trials only a little. **Time**: minutes for most datasets; give a large one a few hours.

## Checking a collection

```bash
for r in /data/collection-eca-pp/*/standardize/result.json; do
  python -c "import json,sys; r=json.load(open(sys.argv[1])); print(r['status'], sys.argv[1])" "$r"
done | sort
```

Rejected datasets keep their `result.json`, so the collection's record stays complete.

## Running a step again

- Run **identify-columns** again on its own after a change of model or platform: the
  previous result moves into `identify_columns/.history/`.
- Run **both steps** again after a new ECA-PP version that changes the product: the gene list or
  the obs columns may differ, and the identify-columns result names obs columns.
