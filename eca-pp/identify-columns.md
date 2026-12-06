# identify-columns

```bash
eca-pp identify-columns OUTDIR_OF_STANDARDIZE/standardized.h5ad -o OUTDIR [options]
```

Finds, among the obs columns of a standardized product, the **batch** column and the
**cell-type** column, and backs the batch choice with small integration trials. It also
reports the organ or tissue column, the sequencing library and the experimental sample when
it can tell them. The input file is not changed.

## How it decides

1. **Profile.** For every obs column: type, number of values, missing share, and a table of
   its values with their cell counts. It also measures which columns nest inside which, and
   derives candidates from the structure of the cell names (a prefix such as a sample or
   channel ID).
2. **One model call** reads the whole profile and returns up to three batch candidates and
   the cell-type column. Values count, not names: a column called `ann0608` whose values are
   cell-type names is a cell-type column. Without a model, rules based on column names take
   its place. Columns that flag cell quality (doublet calls, `is_cell`, `pass_filter` and the
   like) are never batch candidates.
3. **A ladder orders the batch candidates**: first technical and donor columns (sample,
   library, channel, donor), then groups derived from cell names, then conditions, sex,
   other columns and pairs of columns. The model's ranking orders candidates within one rung.
4. **Integration trials** test the candidates in that order, at most `--max-probes`: on a
   subsample of cells, Harmony corrects for the candidate and iLISI measures how well the
   batches mix before and after. Harmony stops when it converges, after at most 100
   iterations (10 before 0.6.6). The first candidate that converges and
   improves the mixing is adopted (`correction: "recommended"`); a candidate whose batches already mix before
   correction is adopted with `correction: "unnecessary"`. If none qualifies, `batch` is `null`
   with a warning. The goal is that the same cell type lines up across samples, so a
   condition or sex column can be adopted too; it is then marked with a warning.

The cell-type column is the authors' annotation, never an algorithmic clustering (`leiden`,
`seurat_clusters`, plain integers). If there is none, `cell_type` is `null`.

The organ or tissue column is found by its name or by known organ names among its values,
without a model.

## Platform

Batches mean different things on different platforms. `--platform` sets it; by default it
is detected from split-pool barcode columns (Parse, SPLiT-seq) and from columns naming the
technology (10x, Drop-seq: droplet; Smart-seq, MARS-seq: plate; Rhapsody, Seq-Well:
microwell). On a split-pool platform every well and sub-library mixes all samples, so these
are not batches, and "no batch" is a normal outcome.

## Samples and libraries

`columns.library` is the sequencing library, found on droplet and microwell data: a grouping
finer than the batch whose groups hold at most 30,000 cells, the most one 10x channel
recovers. `columns.sample` is the experimental sample when the adopted batch is coarser
(a condition, or sex). `sample_unit` names the unit for per-sample QC downstream: `library`
if there is one, else `sample`, else `batch`; without any of them, `whole` for a split-pool
or plate dataset or one of at most 30,000 cells, and `stop` for a large droplet dataset with
no way to tell its samples apart. With `--batch none` such a dataset is `whole` too (0.6.9): you
said it has no batch, so it is one sample. Run again with `--platform` if the platform was wrong.

## Choosing a model

The default backend is the OpenAI Agents SDK with Doubao (model
`doubao-seed-2-1-turbo-260628`), installed by the `openai` extra:

```bash
export ARK_API_KEY=...                 # your Volcano Engine Ark key
# optional: export DOUBAO_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
eca-pp identify-columns ...
```

| Setting | Effect |
| --- | --- |
| `--model ID` or `ECA_PP_AGENT_MODEL` | another model of the chosen backend |
| `HARNESS=claude` + `ANTHROPIC_API_KEY` | Claude Agent SDK (`claude` extra) |
| `HARNESS=deepseek` + `DSH_BIN` | the DeepSeek harness CLI (`llm` extra) |
| `AGENT_WALL_MIN` | time limit of the model call in minutes (default 6) |

Without a key, or when the call fails or times out, the rules based on column names take
over and the result carries an `agent_unavailable` or `agent_failed` warning; the trials run
as usual. A backend is never switched automatically. The model used, its tokens and cost are
in `classification.usage` and `metrics.llm`.

## Options

| Option | Default | Effect |
| --- | --- | --- |
| `--batch COL` or `none` | not set | you name the batch: `COL` is tested alone and stays the batch: `correction` is `"recommended"` when adopted, `"unnecessary"` when the batches already mix or the trial cannot test the column, `"ineffective"` when Harmony converges without the gain, `"not_converged"` when it does not converge in 100 iterations or fails (0.6.6); `none` records no batch and runs no trial. The cell type is still chosen |
| `--max-probes N` | 4 | test at most this many batch candidates |
| `--n-cells N` | adaptive | cells in a trial's subsample: 50 per batch, between 5,000 and 30,000 |
| `--no-probe` | off | no trials: profile and classification only; `batch` is `null` with a warning |
| `--platform P` | `auto` | `droplet`, `plate`, `microwell` or `split-pool` |
| `--seed N` | 0 | seed of the subsample; the same seed on the same number of CPUs gives the same trial measurements |
| `--model ID` | backend default | the model |

Datasets of fewer than 300 cells get no trials (`dataset_too_small_to_probe`); the cell-type
column is still reported.

## Output

| File | Contents |
| --- | --- |
| `result.json` | the profile, candidates, the model's classification and reasons, every trial, and `columns` |
| `batch.tsv` | only when the batch is derived from the cell names: `cell_id<TAB>value` |
| `library.tsv` | the same for a derived library |
| `trial_N/` | the record of each trial |

A derived column is given as the path of its TSV file in `columns.*.value`; tools that take a
batch column, such as `integration-probe --batch-col`, accept either an obs column name or
such a file.

## Running it again

Running into the same folder moves the previous result into `.history/` inside it. Run
identify-columns again whenever you rerun standardize: standardize may drop duplicate obs
columns, and the result names obs columns.
