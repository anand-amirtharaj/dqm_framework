from dqm.models.dqm_models import (
    DQCheckResult,
    EvaluationResult,
    ThresholdConfig,
)


class ThresholdEvaluator:
    """Maps failure percentages to PASS/WARN/FAIL."""

    def evaluate(
        self,
        result: DQCheckResult,
        threshold: ThresholdConfig,
        severity: str,
        action: str,
    ) -> EvaluationResult:
        failure_percentage = result.failure_percentage

        error_breach = self._compare(
            failure_percentage,
            threshold.error_threshold,
            threshold.comparison_operator,
        )
        warning_breach = self._compare(
            failure_percentage,
            threshold.warning_threshold,
            threshold.comparison_operator,
        )

        if error_breach:
            if severity.upper() == "ERROR" or action.upper() == "FAIL":
                return EvaluationResult(
                    status="FAIL",
                    message=result.message or "Error threshold breached",
                )
            return EvaluationResult(
                status="WARN",
                message=result.message or "Error threshold breached",
            )

        if warning_breach:
            return EvaluationResult(
                status="WARN",
                message=result.message or "Warning threshold breached",
            )

        return EvaluationResult(
            status="PASS",
            message=result.message or "Check passed",
        )

    @staticmethod
    def _compare(value, threshold, operator):
        if threshold is None:
            return False

        operator = operator.upper()
        if operator == "GT":
            return value > threshold
        if operator == "GTE":
            return value >= threshold
        if operator == "LT":
            return value < threshold
        if operator == "LTE":
            return value <= threshold
        if operator == "EQ":
            return value == threshold

        raise ValueError(f"Unsupported comparison operator: {operator}")
