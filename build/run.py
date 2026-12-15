"""Execute a solution notebook's code cells locally, with Google services stubbed.

usage: python run.py NOTEBOOK.ipynb CSV_PATH
Google Colab auth and BigQuery calls are replaced by fakes; load_table checks the
DataFrame converts to Arrow (what load_table_from_dataframe does) and run() prints the SQL.
"""
import json, sys, types
nb, csv = sys.argv[1], sys.argv[2]

# --- fakes for google.colab and google.cloud.bigquery ------------------------------------
import pyarrow as pa
colab = types.ModuleType("google.colab"); colab.auth = types.SimpleNamespace(authenticate_user=lambda: None)
bq = types.ModuleType("google.cloud.bigquery")
class Job:
    def result(self): return self
    def to_dataframe(self):
        import pandas as pd; return pd.DataFrame()
class Client:
    def __init__(self, project): self.project = project
    def create_dataset(self, ds, exists_ok=False): print(f"  [fake] create_dataset {ds.ref} {ds.location}")
    def load_table_from_dataframe(self, df, dest, job_config=None):
        t = pa.Table.from_pandas(df, preserve_index=False)
        print(f"  [fake] load {dest}: " + ", ".join(f"{f.name}:{f.type}" for f in t.schema))
        return Job()
    def query(self, sql, job_config=None):
        print(f"  [fake] query default={job_config.default_dataset}\n" + "\n".join("    " + l for l in sql.strip().splitlines()))
        return Job()
class Dataset:
    def __init__(self, ref): self.ref, self.location = ref, None
bq.Client, bq.Dataset = Client, Dataset
bq.LoadJobConfig = lambda **k: types.SimpleNamespace(**k)
bq.QueryJobConfig = lambda **k: types.SimpleNamespace(**k)
google = types.ModuleType("google"); cloud = types.ModuleType("google.cloud"); cloud.bigquery = bq
google.colab, google.cloud = colab, cloud
sys.modules.update({"google": google, "google.colab": colab, "google.cloud": cloud, "google.cloud.bigquery": bq})

# --- run ---------------------------------------------------------------------------------
ns = {}
for i, c in enumerate(json.load(open(nb))["cells"]):
    if c["cell_type"] != "code":
        continue
    src = "".join(c["source"]).replace("https://storage.googleapis.com/ingwane-da4/Superstore.csv", csv)
    lines = src.rstrip().splitlines()
    print(f"=== cell {i}: {lines[0][:70]}")
    try:
        import ast
        tree = ast.parse(src)
        if tree.body and isinstance(tree.body[-1], ast.Expr):
            last = ast.Expression(tree.body.pop().value)
            exec(compile(tree, "cell", "exec"), ns); val = eval(compile(last, "cell", "eval"), ns)
            if val is not None: print(val.head(3).to_string() if hasattr(val, "head") else val)
        else:
            exec(src, ns)
    except Exception as e:
        print(f"!!! ERROR in cell {i}: {type(e).__name__}: {e}"); sys.exit(1)
print("OK - all code cells ran")
