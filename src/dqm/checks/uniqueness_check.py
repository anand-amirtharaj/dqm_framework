from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class UniquenessCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        key_columns = rule.parameters.get("key_columns")

        if not key_columns:
            if rule.column_name:
                key_columns = [rule.column_name]
            else:
                raise ValueError(f"{rule.rule_id}: key_columns required")

        missing_columns = [column for column in key_columns if column not in df.columns]
        if missing_columns:
            raise ValueError(
                f"{rule.rule_id}: key columns not found: {missing_columns}"
            )

        total_records = df.count()

        # NULL-containing keys are treated as duplicate keys when they repeat.
        # A separate completeness rule can independently enforce non-null keys.
        duplicate_keys = (
            df.groupBy(*key_columns)
            .count()
            .filter(F.col("count") > 1)
            .drop("count")
        )

        failed_records_df = df.join(
            duplicate_keys,
            key_columns,
            "inner",
        )
        failed_records = failed_records_df.count()

        failure_percentage = (
            failed_records * 100.0 / total_records
            if total_records > 0
            else 0.0
        )

        return DQCheckResult(
            rule_id=rule.rule_id,
            dataset=rule.dataset,
            column_name=rule.column_name,
            check_type=rule.check_type,
            sub_category=rule.sub_category,
            total_records=total_records,
            failed_records=failed_records,
            failure_percentage=failure_percentage,
            failed_records_df=failed_records_df,
            message=f"{failed_records} records belong to duplicate keys",
        )
