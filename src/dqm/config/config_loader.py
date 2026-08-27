import json

from dqm.models.dqm_models import (
    DatasetConfig,
    RuleConfig,
    ThresholdConfig,
)


class ConfigLoader:
    """Loads all DQM configuration from the control tables."""

    def __init__(self, spark, catalog, schema):
        self.spark = spark
        self.catalog = catalog
        self.schema = schema

    def _table(self, table_name):
        return f"{self.catalog}.{self.schema}.{table_name}"

    @staticmethod
    def _sql_literal(value):
        return str(value).replace("'", "''")

    def load_dataset(self, dataset):
        dataset_literal = self._sql_literal(dataset)
        rows = (
            self.spark.table(self._table("dqm_dataset_config"))
            .filter("active_flag = true")
            .filter(f"upper(dataset) = upper('{dataset_literal}')")
            .collect()
        )

        if not rows:
            raise ValueError(
                f"Dataset '{dataset}' not found in dqm_dataset_config"
            )
        if len(rows) > 1:
            raise ValueError(
                f"Multiple active configurations found for dataset '{dataset}'"
            )

        row = rows[0]
        return DatasetConfig(
            dataset=row["dataset"],
            catalog=row["catalog"],
            schema=row["schema"],
            table_name=row["table_name"],
            active_flag=row["active_flag"],
            execution_enabled=row["execution_enabled"],
            execution_order=row["execution_order"],
            description=row["description"],
        )

    def load_datasets(self):
        rows = (
            self.spark.table(self._table("dqm_dataset_config"))
            .filter("active_flag = true")
            .filter("execution_enabled = true")
            .orderBy("execution_order", "dataset")
            .collect()
        )

        return [
            DatasetConfig(
                dataset=row["dataset"],
                catalog=row["catalog"],
                schema=row["schema"],
                table_name=row["table_name"],
                active_flag=row["active_flag"],
                execution_enabled=row["execution_enabled"],
                execution_order=row["execution_order"],
                description=row["description"],
            )
            for row in rows
        ]

    def load_rules(self, dataset):
        dataset_literal = self._sql_literal(dataset)
        df = (
            self.spark.table(self._table("dqm_check_config"))
            .filter("enabled_flag = true")
            .filter(f"upper(dataset) = upper('{dataset_literal}')")
        )

        rules = []
        for row in df.collect():
            raw_parameters = row["parameters"]
            parameters = {}
            if raw_parameters:
                if isinstance(raw_parameters, str):
                    parameters = json.loads(raw_parameters)
                elif isinstance(raw_parameters, dict):
                    parameters = raw_parameters
                else:
                    parameters = dict(raw_parameters)

            rules.append(
                RuleConfig(
                    rule_id=row["rule_id"],
                    dataset=row["dataset"],
                    column_name=row["column_name"],
                    check_type=row["check_type"],
                    sub_category=row["sub_category"],
                    threshold_id=row["threshold_id"],
                    severity=row["severity"],
                    action=row["action"],
                    enabled=row["enabled_flag"],
                    parameters=parameters,
                    description=row["description"],
                )
            )
        return rules

    def get_reference_datasets(self, rules):
        reference_datasets = set()
        for rule in rules:
            reference_dataset = rule.parameters.get("reference_dataset")
            if reference_dataset:
                reference_datasets.add(str(reference_dataset).upper())
        return sorted(reference_datasets)

    def load_thresholds(self):
        rows = (
            self.spark.table(self._table("dqm_threshold_config"))
            .filter("active_flag = true")
            .collect()
        )
        return {
            row["threshold_id"]: ThresholdConfig(
                threshold_id=row["threshold_id"],
                threshold_type=row["threshold_type"],
                warning_threshold=row["warning_threshold"],
                error_threshold=row["error_threshold"],
                comparison_operator=row["comparison_operator"],
            )
            for row in rows
        }

    def load_emails(self, dataset, notification_type="DQM_FAILURE"):
        dataset_literal = self._sql_literal(dataset)
        notification_literal = self._sql_literal(notification_type)
        rows = (
            self.spark.table(self._table("dqm_email_distribution"))
            .filter("active_flag = true")
            .filter(
                f"upper(notification_type) = upper('{notification_literal}')"
            )
            .filter(
                f"dataset IS NULL OR upper(dataset) = upper('{dataset_literal}')"
            )
            .select("email_address")
            .distinct()
            .collect()
        )
        return [row["email_address"] for row in rows]
