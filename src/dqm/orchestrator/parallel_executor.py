from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, List

from dqm.models.dqm_models import (
    DatasetExecutionContext,
)


class ParallelExecutionResult:
    """
    Result of executing one dataset through the parallel executor.
    """

    def __init__(
        self,
        dataset: str,
        success: bool,
        result=None,
        error: Exception = None,
    ):
        self.dataset = dataset
        self.success = success
        self.result = result
        self.error = error


class ParallelExecutor:
    """
    Executes independent dataset DQM executions concurrently.

    Dataset-level parallelism is controlled using
    max_parallel_datasets.

    The executor is intentionally generic. It does not contain
    DQM-specific logic.
    """

    def __init__(self, max_parallel_datasets: int):
        if max_parallel_datasets < 1:
            raise ValueError(
                "max_parallel_datasets must be greater than or equal to 1"
            )

        self.max_parallel_datasets = max_parallel_datasets

    def execute(
        self,
        execution_contexts: List[DatasetExecutionContext],
        execution_function: Callable,
    ) -> List[ParallelExecutionResult]:
        """
        Execute all supplied dataset contexts concurrently.

        Parameters
        ----------
        execution_contexts:
            DatasetExecutionContext objects.

        execution_function:
            Function responsible for executing DQM for one
            DatasetExecutionContext.

        Returns
        -------
        List[ParallelExecutionResult]
        """

        if not execution_contexts:
            return []

        results = []

        with ThreadPoolExecutor(
            max_workers=self.max_parallel_datasets
        ) as executor:

            future_to_context = {
                executor.submit(
                    execution_function,
                    context
                ): context
                for context in execution_contexts
            }

            for future in as_completed(future_to_context):

                context = future_to_context[future]

                try:
                    result = future.result()

                    results.append(
                        ParallelExecutionResult(
                            dataset=context.dataset_config.dataset,
                            success=True,
                            result=result,
                        )
                    )

                except Exception as exc:

                    results.append(
                        ParallelExecutionResult(
                            dataset=context.dataset_config.dataset,
                            success=False,
                            error=exc,
                        )
                    )

        return results