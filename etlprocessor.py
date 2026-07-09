import csv
import logging
import sqlite3
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_etl(db_path, csv1, csv2):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS shipments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            shipment_identifier TEXT,
            product TEXT,
            on_time TEXT,
            origin_warehouse TEXT,
            destination_store TEXT,
            driver_identifier TEXT
        )
        """
    )

    shipping_metadata = {}
    with open(csv2, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            shipping_metadata[row["shipment_identifier"]] = row

    with open(csv1, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ship_id = row["shipment_identifier"]
            meta = shipping_metadata.get(ship_id)

            if meta:
                data_to_insert = (
                    row["shipment_identifier"],
                    row["product"],
                    row["on_time"],
                    meta.get("origin_warehouse"),
                    meta.get("destination_store"),
                    meta.get("driver_identifier"),
                )
                cursor.execute(
                    """
                    INSERT INTO shipments (
                        shipment_identifier,
                        product,
                        on_time,
                        origin_warehouse,
                        destination_store,
                        driver_identifier
                    ) VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    data_to_insert,
                )

    conn.commit()
    conn.close()
    logger.info("ETL process completed successfully.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    run_etl(str(root / "shipment_database.db"), str(root / "shipping_data_1.csv"), str(root / "shipping_data_2.csv"))