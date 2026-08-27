from abc import ABC, abstractmethod

from pyspark.sql import DataFrame

from dqm.models.dqm_models import DQCheckResult, RuleConfig


class DQCheck(ABC):

    @abstractmethod
    def execute(
        self,
        df: DataFrame,
        rule: RuleConfig
    ) -> DQCheckResult:
        """
        Execute a DQ rule.

        Implementations must:
        - evaluate the supplied DataFrame
        - identify failed records
        - return DQCheckResult
        """

        raise NotImplementedError