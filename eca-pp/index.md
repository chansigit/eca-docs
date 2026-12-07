# ECA-PP

```{image} ../assets/eca-pp-logo.svg
:alt: ECA-PP logo
:width: 120px
:align: right
```

**Standardized preprocessing for published single-cell RNA-seq data.**

ECA-PP takes one H5AD file as its authors published it and gives it a consistent
starting point. It finds the raw counts, maps the gene names onto a fixed gene list
for the species, computes quality-control measurements, and identifies the batch and
cell-type columns, testing its batch choice with small integration trials. Every step
writes a `result.json` that records what it decided and why. The source file is never
changed.

```bash
eca-pp run /data/study.h5ad -o /data/study-eca-pp
```

ECA-PP is the first stage of ECA-RSI, which reviews, integrates and annotates its
products. You can also use ECA-PP on its own. This guide covers ECA-PP 0.6.13.

```{toctree}
:maxdepth: 1

installation
quickstart
results
standardize
identify-columns
subset-and-probe
many-datasets
faq
```

The source is on [GitHub](https://github.com/chansigit/eca-pp). A walkthrough in Chinese
with a real mouse dataset is in the repository:
[docs/tutorial.md](https://github.com/chansigit/eca-pp/blob/main/docs/tutorial.md).
