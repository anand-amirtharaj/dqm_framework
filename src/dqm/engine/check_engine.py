from dqm.checks.completeness_check import CompletenessCheck
from dqm.checks.custom_rule_check import CustomRuleCheck
from dqm.checks.relationship_check import RelationshipCheck
from dqm.checks.schema_check import SchemaCheck
from dqm.checks.uniqueness_check import UniquenessCheck
from dqm.checks.volume_check import VolumeCheck


class CheckEngine:
    """Routes a configured rule to the generic check implementation."""

    def __init__(self):
        self.registry = {
            "COMPLETENESS": CompletenessCheck(),
            "UNIQUENESS": UniquenessCheck(),
            "SCHEMA": SchemaCheck(),
            "VOLUME": VolumeCheck(),
            "RELATIONSHIP": RelationshipCheck(),
            "CUSTOM": CustomRuleCheck(),
        }

    def execute(self, df, rule, runtime_context=None):
        check_type = rule.check_type.upper()
        check = self.registry.get(check_type)

        if not check:
            raise ValueError(f"Unsupported check type: {rule.check_type}")

        if check_type == "RELATIONSHIP":
            runtime_context = runtime_context or {"datasets": {}}
            reference_dataset = rule.parameters.get("reference_dataset")
            if not reference_dataset:
                raise ValueError(
                    f"{rule.rule_id}: reference_dataset required"
                )

            reference_dataset = str(reference_dataset).upper()
            reference_df = runtime_context["datasets"].get(reference_dataset)
            if reference_df is None:
                raise ValueError(
                    f"{rule.rule_id}: reference dataset "
                    f"'{reference_dataset}' was not loaded"
                )

            return check.execute_with_reference(
                df=df,
                reference_df=reference_df,
                rule=rule,
            )

        return check.execute(df, rule)
