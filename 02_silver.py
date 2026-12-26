# Databricks notebook source
from pyspark.sql.functions import col

df = spark.table("workspace.airline.bronze_flights")

clean = (df
         .filter(col("flight_id").isNotNull())
         .dropDuplicates(["flight_id", "flight_date"]))

clean.write.mode("overwrite").saveAsTable("workspace.airline.silver_flights")

display(spark.table("workspace.airline.silver_flights"))