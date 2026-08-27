import uuid
from datetime import datetime

from dqm.alert.alert_service import AlertService
from dqm.config.config_loader import ConfigLoader
from dqm.engine.check_engine import CheckEngine
from dqm.engine.threshold_evaluator import ThresholdEvaluator
from dqm.models.dqm_models import DatasetExecutionContext
from dqm.orchestrator.parallel_executor import ParallelExecutor
from dqm.writers.error_writer import ErrorWriter
from dqm.writers.result_writer import ResultWriter


class DQMOrchestrator:
    """Runs the same DQM engine for every configured dataset."""

    def __init__(
        self,
        spark,
        catalog,
        schema,
        max_parallel_datasets=5,
    ):
        self.spark = spark
        self.catalog = catalog
        self.schema = schema

        self.loader = ConfigLoader(
            spark=spark,
            catalog=catalog,
            schema=schema,
        )

        self.check_engine = CheckEngine()

        self.threshold_evaluator = ThresholdEvaluator()

        self.result_writer = ResultWriter(
            spark=spark,
            catalog=catalog,
            schema=schema,
        )

        self.error_writer = ErrorWriter(
            spark=spark,
            catalog=catalog,
            schema=schema,
        )

        self.alert_service = AlertService()

        self.parallel_executor = ParallelExecutor(
            max_parallel_datasets=max_parallel_datasets
        )

    # ========================================================
    # RUN BATCH
    # ========================================================

    def run_batch(self, datasets=None):
        """
        Execute DQM for all configured datasets.

        Dataset preparation is performed first. Once all
        DatasetExecutionContext objects have been created,
        dataset-level DQM execution runs in parallel.
        """

        batch_execution_id = str(uuid.uuid4())
        batch_start = datetime.utcnow()

        # ----------------------------------------------------
        # 1. Load dataset configuration
        # ----------------------------------------------------

        if datasets is None:

            dataset_configs = self.loader.load_datasets()

        else:

            dataset_configs = []

            for dataset in datasets:

                config = self.loader.load_dataset(
                    dataset
                )

                if (
                    config.active_flag
                    and config.execution_enabled
                ):
                    dataset_configs.append(config)

            dataset_configs.sort(
                key=lambda config: (
                    config.execution_order
                    if config.execution_order is not None
                    else 999999,
                    config.dataset,
                )
            )

        # ----------------------------------------------------
        # No datasets
        # ----------------------------------------------------

        if not dataset_configs:

            return {
                "execution_id": batch_execution_id,
                "status": "PASS",
                "datasets_executed": 0,
                "datasets_failed": 0,
                "datasets_warning": 0,
                "results": [],
                "execution_start_ts": batch_start,
                "execution_end_ts": datetime.utcnow(),
            }

        # ----------------------------------------------------
        # 2. Load thresholds once for the entire batch
        # ----------------------------------------------------

        thresholds = self.loader.load_thresholds()

        # ----------------------------------------------------
        # 3. Load physical datasets and build execution
        #    contexts.
        #
        #    This phase remains sequential intentionally.
        #    It prepares all inputs before parallel execution.
        # ----------------------------------------------------

        dataset_cache = {}

        execution_contexts = []

        for dataset_config in dataset_configs:

            dataset = dataset_config.dataset

            # ------------------------------------------------
            # Load primary dataset
            # ------------------------------------------------

            df = self._load_dataset(
                dataset_config,
                dataset_cache,
            )

            # ------------------------------------------------
            # Load rules
            # ------------------------------------------------

            rules = self.loader.load_rules(
                dataset
            )

            # ------------------------------------------------
            # Load required reference datasets
            # ------------------------------------------------

            reference_datasets = {}

            for reference_dataset in (
                self.loader.get_reference_datasets(rules)
            ):

                reference_config = (
                    self.loader.load_dataset(
                        reference_dataset
                    )
                )

                reference_datasets[
                    reference_dataset
                ] = self._load_dataset(
                    reference_config,
                    dataset_cache,
                )

            # ------------------------------------------------
            # Create execution context
            # ------------------------------------------------

            context = DatasetExecutionContext(
                dataset_config=dataset_config,
                dataframe=df,
                runtime_context={
                    "datasets": reference_datasets
                },
                execution_id=batch_execution_id,
                thresholds=thresholds,
            )

            execution_contexts.append(
                context
            )

        # ----------------------------------------------------
        # 4. Execute datasets in parallel
        # ----------------------------------------------------

        parallel_results = (
            self.parallel_executor.execute(
                execution_contexts=execution_contexts,
                execution_function=self.run_context,
            )
        )

        # ----------------------------------------------------
        # 5. Preserve configured dataset order in final
        #    response.
        # ----------------------------------------------------

        result_by_dataset = {
            result.dataset: result
            for result in parallel_results
        }

        batch_results = []

        for dataset_config in dataset_configs:

            dataset = dataset_config.dataset

            parallel_result = (
                result_by_dataset.get(dataset)
            )

            if parallel_result is None:

                batch_results.append(
                    {
                        "execution_id": batch_execution_id,
                        "dataset": dataset,
                        "status": "FAIL",
                        "rules_executed": 0,
                        "rules_failed": 0,
                        "rules_warning": 0,
                        "rule_results": [],
                        "error": (
                            "Dataset execution result was not returned"
                        ),
                    }
                )

                continue

            if parallel_result.success:

                batch_results.append(
                    parallel_result.result
                )

            else:

                batch_results.append(
                    {
                        "execution_id": batch_execution_id,
                        "dataset": dataset,
                        "status": "FAIL",
                        "rules_executed": 0,
                        "rules_failed": 0,
                        "rules_warning": 0,
                        "rule_results": [],
                        "error": str(
                            parallel_result.error
                        ),
                    }
                )

        # ----------------------------------------------------
        # 6. Batch status
        # ----------------------------------------------------

        statuses = [
            result["status"]
            for result in batch_results
        ]

        return {
            "execution_id": batch_execution_id,
            "status": self._overall_status(
                statuses
            ),
            "datasets_executed": len(
                batch_results
            ),
            "datasets_failed": sum(
                status == "FAIL"
                for status in statuses
            ),
            "datasets_warning": sum(
                status == "WARN"
                for status in statuses
            ),
            "results": batch_results,
            "execution_start_ts": batch_start,
            "execution_end_ts": datetime.utcnow(),
        }

    # ========================================================
    # RUN CONTEXT
    # ========================================================

    def run_context(
        self,
        execution_context: DatasetExecutionContext,
    ):
        """
        Execute DQM for one prepared dataset context.

        This method is the unit of parallel execution.
        """

        dataset = (
            execution_context.dataset_config.dataset
        )

        return self.run(
            dataset=dataset,
            df=execution_context.dataframe,
            runtime_context=(
                execution_context.runtime_context
            ),
            execution_id=(
                execution_context.execution_id
            ),
            thresholds=(
                execution_context.thresholds
            ),
        )

    # ========================================================
    # RUN ONE DATASET
    # ========================================================

    def run(
        self,
        dataset,
        df,
        runtime_context=None,
        execution_id=None,
        thresholds=None,
    ):
        """
        Execute DQM for one dataset.

        This method remains compatible with the original
        single-dataset execution interface.
        """

        execution_id = (
            execution_id
            or str(uuid.uuid4())
        )

        execution_start = datetime.utcnow()

        rules = self.loader.load_rules(
            dataset
        )

        thresholds = (
            thresholds
            or self.loader.load_thresholds()
        )

        statuses = []
        rule_results = []

        for rule in rules:

            result = self.check_engine.execute(
                df=df,
                rule=rule,
                runtime_context=(
                    runtime_context
                    or {"datasets": {}}
                ),
            )

            threshold = thresholds.get(
                rule.threshold_id
            )

            if threshold is None:

                raise ValueError(
                    f"Threshold {rule.threshold_id} "
                    f"not found for rule {rule.rule_id}"
                )

            evaluation = (
                self.threshold_evaluator.evaluate(
                    result=result,
                    threshold=threshold,
                    severity=rule.severity,
                    action=rule.action,
                )
            )

            execution_end = datetime.utcnow()

            # ------------------------------------------------
            # Result
            # ------------------------------------------------

            self.result_writer.write(
                execution_id=execution_id,
                rule=rule,
                check_result=result,
                evaluation=evaluation,
                threshold=threshold,
                execution_start_ts=execution_start,
                execution_end_ts=execution_end,
            )

            # ------------------------------------------------
            # Errors
            # ------------------------------------------------

            self.error_writer.write(
                execution_id=execution_id,
                rule=rule,
                check_result=result,
            )

            statuses.append(
                evaluation.status
            )

            rule_results.append(
                {
                    "rule_id": rule.rule_id,
                    "status": evaluation.status,
                    "message": evaluation.message,
                    "failed_records": (
                        result.failed_records
                    ),
                    "failure_percentage": (
                        result.failure_percentage
                    ),
                }
            )

        overall_status = self._overall_status(
            statuses
        )

        # ----------------------------------------------------
        # Failure alert
        # ----------------------------------------------------

        if overall_status == "FAIL":

            recipients = self.loader.load_emails(
                dataset
            )

            if recipients:

                self.alert_service.send(
                    recipients=recipients,
                    subject=(
                        f"DQM FAILURE - {dataset}"
                    ),
                    body=(
                        f"DQM execution {execution_id} "
                        f"failed for dataset {dataset}."
                    ),
                )

        return {
            "execution_id": execution_id,
            "dataset": dataset,
            "status": overall_status,
            "rules_executed": len(rules),
            "rules_failed": sum(
                status == "FAIL"
                for status in statuses
            ),
            "rules_warning": sum(
                status == "WARN"
                for status in statuses
            ),
            "rule_results": rule_results,
        }

    # ========================================================
    # LOAD DATASET
    # ========================================================

    def _load_dataset(
        self,
        dataset_config,
        dataset_cache,
    ):
        dataset = dataset_config.dataset.upper()

        if dataset in dataset_cache:
            return dataset_cache[dataset]

        table_name = (
            f"{dataset_config.catalog}."
            f"{dataset_config.schema}."
            f"{dataset_config.table_name}"
        )

        df = self.spark.table(
            table_name
        )

        dataset_cache[dataset] = df

        return df

    # ========================================================
    # OVERALL STATUS
    # ========================================================

    @staticmethod
    def _overall_status(statuses):

        if "FAIL" in statuses:
            return "FAIL"

        if "WARN" in statuses:
            return "WARN"

        return "PASS"