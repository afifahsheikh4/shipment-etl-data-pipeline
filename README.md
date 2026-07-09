# Shipment ETL Data Pipeline

## Overview

A data engineering project designed to consolidate disparate shipping CSV files into a centralized SQLite database. The pipeline performs Extract, Transform, and Load (ETL) operations, including joining relational data from two separate sources based on `shipping_id`.

## Tech Stack

- **Language:** Python 3.x
- **Database:** SQLite
- **Libraries:** csv, sqlite3, logging

## Features

- **Data Munging:** Combines product shipment data with origin/destination metadata.
- **Efficient Lookup:** Uses hash-map (dictionary) lookups for O(1) performance when joining datasets.
- **Logging:** Provides real-time feedback on pipeline status.

## How to Run

1. Clone the repository.
2. Place your `shipment_data_1.csv` and `shipment_data_2.csv` in the `data/` folder.
3. Run the script: `python src/etl_processor.py`
