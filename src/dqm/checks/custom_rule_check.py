from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class CustomRuleCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        expression = rule.parameters.get("expression")
        if not expression:
            raise ValueError(
                f"{rule.rule_id}: parameters.expression required"
            )

        total_records = df.count()

        # A DQ rule is considered passed only when its expression is TRUE.
        # NULL therefore belongs to the failed set as well.
        failed_records_df = df.filter(
            F.expr(f"NOT ({expression}) OR ({expression}) IS NULL")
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
            message=f"{failed_records} records failed custom rule",
        )
