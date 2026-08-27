from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from dqm.checks.base_check import DQCheck
from dqm.models.dqm_models import DQCheckResult, RuleConfig


class RelationshipCheck(DQCheck):
    def execute(self, df: DataFrame, rule: RuleConfig) -> DQCheckResult:
        raise RuntimeError(
            "Relationship checks require a reference DataFrame. "
            "Use execute_with_reference()."
        )

    def execute_with_reference(
        self,
        df: DataFrame,
        reference_df: DataFrame,
        rule: RuleConfig,
    ) -> DQCheckResult:
        source_column = rule.column_name
        reference_column = rule.parameters.get("reference_column")

        if not source_column:
            raise ValueError(f"{rule.rule_id}: source column required")
        if not reference_column:
            raise ValueError(
                f"{rule.rule_id}: reference_column required"
            )
        if source_column not in df.columns:
            raise ValueError(
                f"{rule.rule_id}: source column '{source_column}' not found"
            )
        if reference_column not in reference_df.columns:
            raise ValueError(
                f"{rule.rule_id}: reference column '{reference_column}' not found"
            )

        total_records = df.count()

        reference_values = (
            reference_df.select(reference_column)
            .where(F.col(reference_column).isNotNull())
            .dropDuplicates()
        )

        # NULL source values are handled by a separate completeness rule.
        # Relationship validation therefore only evaluates non-null keys.
        source_to_validate = df.where(F.col(source_column).isNotNull())
        failed_records_df = source_to_validate.join(
            reference_values,
            source_to_validate[source_column] == reference_values[reference_column],
            "left_anti",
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
            column_name=source_column,
            check_type=rule.check_type,
            sub_category=rule.sub_category,
            total_records=total_records,
            failed_records=failed_records,
            failure_percentage=failure_percentage,
            failed_records_df=failed_records_df,
            message=(
                f"{failed_records} records failed relationship validation"
            ),
        )
