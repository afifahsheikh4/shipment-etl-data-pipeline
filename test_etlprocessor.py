import sqlite3
import tempfile
import unittest
from pathlib import Path

from etlprocessor import run_etl


class ETLProcessorTests(unittest.TestCase):
    def test_run_etl_creates_shipments_table_and_inserts_rows(self):
        root = Path(__file__).resolve().parent

        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "test_shipments.db"
            run_etl(
                str(db_path),
                str(root / "shipping_data_1.csv"),
                str(root / "shipping_data_2.csv"),
            )

            with sqlite3.connect(db_path) as conn:
                row_count = conn.execute("SELECT COUNT(*) FROM shipments").fetchone()[0]
                self.assertGreater(row_count, 0)
            conn.close()


if __name__ == "__main__":
    unittest.main()
