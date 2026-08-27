from pyspark.sql import Row


class ResultWriter:
    def __init__(self, spark, catalog, schema):
        self.spark = spark
        self.table = f"{catalog}.{schema}.dqm_results"

    def write(
        self,
        execution_id,
        rule,
        check_result,
        evaluation,
        threshold,
        execution_start_ts,
        execution_end_ts,
    ):
        if evaluation.status == "WARN":
            applied_threshold = threshold.warning_threshold
        elif evaluation.status == "FAIL":
            applied_threshold = threshold.error_threshold
        else:
            applied_threshold = threshold.warning_threshold

        row = Row(
            execution_id=execution_id,
            rule_id=rule.rule_id,
            dataset=rule.dataset,
            column_name=rule.column_name,
            check_type=rule.check_type,
            sub_category=rule.sub_category,
            total_records=check_result.total_records,
            failed_records=check_result.failed_records,
            failure_percentage=float(check_result.failure_percentage),
            threshold_id=threshold.threshold_id,
            applied_threshold=(
                float(applied_threshold)
                if applied_threshold is not None
                else None
            ),
            severity=rule.severity,
            action=rule.action,
            status=evaluation.status,
            message=evaluation.message,
            execution_start_ts=execution_start_ts,
            execution_end_ts=execution_end_ts,
            created_ts=execution_end_ts,
        )

        (
            self.spark.createDataFrame([row])
            .write.mode("append")
            .saveAsTable(self.table)
        )
