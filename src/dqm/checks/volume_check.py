from pyspark.sql import DataFrame

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class VolumeCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        total_records = df.count()
        expected_record_count = rule.parameters.get("expected_record_count")

        if expected_record_count is None:
            raise ValueError(
                f"{rule.rule_id}: expected_record_count required"
            )

        expected_record_count = float(expected_record_count)

        if expected_record_count == 0:
            failure_percentage = 0.0 if total_records == 0 else 100.0
        else:
            failure_percentage = (
                abs(total_records - expected_record_count)
                * 100.0
                / expected_record_count
            )

        # Volume deviation is a dataset-level condition, not a row-level error.
        # Do not manufacture a source row in DQM_ERRORS.
        return DQCheckResult(
            rule_id=rule.rule_id,
            dataset=rule.dataset,
            column_name=None,
            check_type=rule.check_type,
            sub_category=rule.sub_category,
            total_records=total_records,
            failed_records=0,
            failure_percentage=failure_percentage,
            failed_records_df=None,
            message=(
                f"Actual={total_records}, Expected={expected_record_count}, "
                f"Deviation={failure_percentage:.4f}%"
            ),
        )
