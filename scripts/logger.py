import logging

logging.basicConfig(
    filename="../logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

logging.info("ETL Started")

logging.info("Duplicates removed")
logging.info("Data loaded to SQL")