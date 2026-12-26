# Databricks notebook source
from pyspark.sql.functions import count, avg, round

df = spark.table("workspace.airline.silver_flights")

gold = (df.groupBy("flight_date", "airline")
        .agg(count("*").alias("total_flights"),
             round(avg("delay_min"), 2).alias("avg_delay_min")))

gold.write.mode("overwrite").saveAsTable("workspace.airline.gold_airline_daily")

display(spark.table("workspace.airline.gold_airline_daily"))