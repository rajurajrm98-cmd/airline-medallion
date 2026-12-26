# Databricks notebook source
from pyspark.sql.functions import col

silver = spark.table("workspace.airline.silver_flights")
gold = spark.table("workspace.airline.gold_airline_daily")

assert silver.filter(col("flight_id").isNull()).count() == 0, "Null flight_id found"
assert silver.count() == silver.dropDuplicates(["flight_id", "flight_date"]).count(), "Duplicates found"
assert gold.agg({"total_flights": "sum"}).first()[0] == silver.count(), "Gold count mismatch"

print("All checks passed")