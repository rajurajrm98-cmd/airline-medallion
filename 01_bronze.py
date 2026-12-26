# Databricks notebook source
from pyspark.sql.functions import current_timestamp

df = (spark.read
      .option("header", True)
      .option("inferSchema", True)
      .csv("/Volumes/workspace/airline/landing/flights.csv"))

df = df.withColumn("ingest_time", current_timestamp())

df.write.mode("overwrite").saveAsTable("workspace.airline.bronze_flights")

display(spark.table("workspace.airline.bronze_flights"))