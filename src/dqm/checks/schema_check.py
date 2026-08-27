from pyspark.sql import DataFrame

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class SchemaCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        total_records = df.count()
        failed_records = 0
        message = "Schema check passed"
        sub_category = (rule.sub_category or "").upper()

        if sub_category == "COLUMN_EXISTS":
            if not rule.column_name:
                raise ValueError(f"{rule.rule_id}: column_name required")

            if rule.column_name not in df.columns:
                message = f"Column '{rule.column_name}' does not exist"
                failure_percentage = 100.0 if total_records >= 0 else 0.0
                return DQCheckResult(
                    rule_id=rule.rule_id,
                    dataset=rule.dataset,
                    column_name=rule.column_name,
                    check_type=rule.check_type,
                    sub_category=rule.sub_category,
                    total_records=total_records,
                    failed_records=0,
                    failure_percentage=failure_percentage,
                    failed_records_df=None,
                    message=message,
                )

        elif sub_category == "DATA_TYPE":
            if not rule.column_name:
                raise ValueError(f"{rule.rule_id}: column_name required")

            expected_type = rule.parameters.get("expected_data_type")
            if not expected_type:
                raise ValueError(
                    f"{rule.rule_id}: expected_data_type required"
                )

            actual_types = {
                field.name: field.dataType.simpleString()
                for field in df.schema.fields
            }
            actual_type = actual_types.get(rule.column_name)

            if actual_type != expected_type:
                return DQCheckResult(
                    rule_id=rule.rule_id,
                    dataset=rule.dataset,
                    column_name=rule.column_name,
                    check_type=rule.check_type,
                    sub_category=rule.sub_category,
                    total_records=total_records,
                    failed_records=0,
                    failure_percentage=100.0,
                    failed_records_df=None,
                    message=(
                        f"Expected type '{expected_type}', found '{actual_type}'"
                    ),
                )
        else:
            raise ValueError(
                f"Unsupported schema sub_category: {rule.sub_category}"
            )

        return DQCheckResult(
            rule_id=rule.rule_id,
            dataset=rule.dataset,
            column_name=rule.column_name,
            check_type=rule.check_type,
            sub_category=rule.sub_category,
            total_records=total_records,
            failed_records=failed_records,
            failure_percentage=0.0,
            failed_records_df=None,
            message=message,
        )
