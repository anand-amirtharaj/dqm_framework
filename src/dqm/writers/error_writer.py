import json

from pyspark.sql import Row
from pyspark.sql import functions as F


class ErrorWriter:
    def __init__(self, spark, catalog, schema):
        self.spark = spark
        self.table = f"{catalog}.{schema}.dqm_errors"

    def write(self, execution_id, rule, check_result):
        failed_df = check_result.failed_records_df

        if failed_df is not None:
            if not failed_df.take(1):
                return

            error_df = failed_df.select(
                F.expr("uuid()").alias("error_id"),
                F.lit(execution_id).alias("execution_id"),
                F.lit(rule.rule_id).alias("rule_id"),
                F.lit(rule.dataset).alias("dataset"),
                F.lit(rule.column_name).alias("column_name"),
                F.lit(rule.check_type).alias("check_type"),
                F.lit(rule.sub_category).alias("sub_category"),
                F.lit(rule.sub_category or rule.check_type).alias("error_type"),
                F.to_json(
                    F.struct(*[F.col(column) for column in failed_df.columns])
                ).alias("error_details"),
                F.current_timestamp().alias("created_ts"),
            )
            (
                error_df.write.mode("append").saveAsTable(self.table)
            )
            return

        # Dataset-level checks (schema/volume) do not have a failing source row.
        # Persist one structured error describing the condition instead of
        # fabricating an arbitrary source record.
        if check_result.failed_records > 0 or check_result.failure_percentage > 0:
            details = {
                "dataset": rule.dataset,
                "column_name": rule.column_name,
                "check_type": rule.check_type,
                "sub_category": rule.sub_category,
                "failed_records": check_result.failed_records,
                "failure_percentage": check_result.failure_percentage,
                "message": check_result.message,
            }
            row = Row(
                error_id=None,
                execution_id=execution_id,
                rule_id=rule.rule_id,
                dataset=rule.dataset,
                column_name=rule.column_name,
                check_type=rule.check_type,
                sub_category=rule.sub_category,
                error_type=rule.sub_category or rule.check_type,
                error_details=json.dumps(details),
                created_ts=None,
            )
            error_df = self.spark.createDataFrame([row])
            error_df = (
                error_df
                .withColumn("error_id", F.expr("uuid()"))
                .withColumn("created_ts", F.current_timestamp())
            )
            (
                error_df.write.mode("append").saveAsTable(self.table)
            )
