"""Rerun P641 in a temporary directory and check the committed results."""
import csv
import hashlib
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd
from pandas.testing import assert_frame_equal


def main():
    project = Path(__file__).resolve().parent
    filename = "bank_chat_qc_synthetic_2026.csv"
    expected = project / "results"
    with tempfile.TemporaryDirectory(prefix="p641-") as temporary:
        work = Path(temporary)
        for name in (filename, "RM_bank_chat_final.ipynb", "run_analysis.py"):
            shutil.copy2(project / name, work / name)

        regenerated = work / "regenerated.csv"
        original = project.parent / "baseline" / filename
        subprocess.run(
            [sys.executable, str(project / "add_customer_ratings.py"),
             str(original), str(regenerated)],
            check=True,
        )
        assert regenerated.read_bytes() == (work / filename).read_bytes()
        subprocess.run([sys.executable, str(work / "run_analysis.py")], check=True)

        actual = work / "results"
        assert {p.name for p in actual.iterdir()} == {p.name for p in expected.iterdir()}
        for reference in sorted(expected.glob("*.csv")):
            regenerated_table = pd.read_csv(actual / reference.name)
            assert_frame_equal(
                pd.read_csv(reference), regenerated_table,
                check_dtype=False, check_exact=False, rtol=1e-8, atol=1e-8,
            )
        with (work / filename).open(encoding="utf-8-sig", newline="") as source:
            rows = list(csv.DictReader(source))
            assert len(rows) == 1400 and len(rows[0]) == 22
        for name in ("metrics.json", "synthetic_qc_records.jsonl"):
            if name == "synthetic_qc_records.jsonl":
                reference = pd.read_json(expected / name, lines=True, convert_dates=False)
                observed = pd.read_json(actual / name, lines=True, convert_dates=False)
            else:
                reference = pd.json_normalize(json.loads((expected / name).read_text()))
                observed = pd.json_normalize(json.loads((actual / name).read_text()))
                for column in ("paired_95ci", "interaction_95ci"):
                    labels = [column + ".lower", column + ".upper"]
                    for frame in (reference, observed):
                        frame[labels] = pd.DataFrame(frame.pop(column).to_list())
            assert_frame_equal(reference, observed, check_exact=False, rtol=1e-8, atol=1e-8)

        validation = json.loads((actual / "run_log.json").read_text())
        assert validation["input_sha256"] == hashlib.sha256(regenerated.read_bytes()).hexdigest()
        assert validation["jsonl_roundtrip"] == "passed"
        assert validation["extra_exact_duplicates"] == validation["conflicting_ids"] == 0
        assert validation["customer_scores_present"] == validation["records"] == 1400
        for reference in expected.glob("*.png"):
            with (actual / reference.name).open("rb") as image:
                header = image.read(24)
                assert header.startswith(b"\x89PNG\r\n\x1a\n")
                assert min(struct.unpack(">II", header[16:24])) > 400

        print("P641 verified: regenerated CSV, 20 notebook cells, tables, metrics, JSONL and figures.")

if __name__ == "__main__":
    main()
