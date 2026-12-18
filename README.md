# DA4 - Module 5 - Notebooks

- `nb1_learner.ipynb`, `nb2_learner.ipynb`, `nb3_learner.ipynb` - Wednesday's learner notebooks (task cells empty)
- `nb4_learner.ipynb` - Friday's testing notebook: tests with `assert` against `yourname_dw`
- `solutions/nbN.txt` - paste-in solutions, one block per task cell
- `solutions/nbN_solution.ipynb` - the complete notebooks

Notebooks 1-3 rebuild Tuesday's SQL Server warehouse exactly (same tables, columns and counts) and load it into each learner's own BigQuery dataset `yourname_dw` in project `ingwane-da4m5`.

GCP setup (project, roles including `roles/bigquery.user` so learners can create their dataset) is in `docs/day3/gcp-setup.md` in the trainer repo `qaalabs/DA4M5G`.

## Regenerating the notebooks

The notebooks are generated from `build/nbsrc.py` (cell list; task cells carry both the learner stub and the solution). If you edit a notebook in Colab instead, the generator goes stale.

```
python build/make.py .                                   # writes nbN_learner.ipynb, solutions/nbN_solution.ipynb, solutions/nbN.txt
python build/run.py solutions/nb2_solution.ipynb Superstore.csv   # runs a solution locally, BigQuery stubbed (needs pandas, pyarrow)
```
