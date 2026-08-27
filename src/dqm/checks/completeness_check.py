from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class CompletenessCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        if not rule.column_name:
            raise ValueError(f"{rule.rule_id}: column_name is required")

        column = F.col(rule.column_name)
        total_records = df.count()
        sub_category = (rule.sub_category or "").upper()

        if sub_category == "BLANK":
            invalid_condition = (
                column.isNull()
                | (F.trim(column.cast("string")) == "")
            )
        elif sub_category in ("NULL", "MANDATORY"):
            invalid_condition = column.isNull()
        else:
            raise ValueError(
                f"Unsupported completeness sub_category: {rule.sub_category}"
            )

        failed_records_df = df.filter(invalid_condition)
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
            message=f"{failed_records} records failed completeness check",
        )
