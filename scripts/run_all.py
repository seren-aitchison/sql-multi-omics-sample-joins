import csv
import sqlite3
from pathlib import Path

sql_text = Path("sql/01_multi_omics_join_audit.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE samples_master (sample_id TEXT, batch_id TEXT)")
cur.execute("CREATE TABLE rna_assay (sample_id TEXT, rna_score REAL)")
cur.execute("CREATE TABLE prot_assay (sample_id TEXT, prot_score REAL)")

cur.executemany("INSERT INTO samples_master VALUES (?, ?)", [("S1", "B1"), ("S2", "B1"), ("S3", "B2"), ("S4", "B2")])
cur.executemany("INSERT INTO rna_assay VALUES (?, ?)", [("S1", 1.2), ("S2", 0.4), ("S3", -0.5)])
cur.executemany("INSERT INTO prot_assay VALUES (?, ?)", [("S1", 0.9), ("S3", 0.2), ("S4", 1.1)])

res = cur.execute(sql_text)
cols = [d[0] for d in res.description]
out_rows = res.fetchall()

out_path = Path("results/multi_omics_join_audit.csv")
with out_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(out_rows)
print(f"Wrote {len(out_rows)} rows to {out_path}")
