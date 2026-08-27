from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from pyspark.sql import DataFrame


@dataclass(frozen=True)
class DatasetConfig:
    dataset: str
    catalog: str
    schema: str
    table_name: str
    active_flag: bool
    execution_enabled: bool
    execution_order: Optional[int] = None
    description: Optional[str] = None


@dataclass(frozen=True)
class RuleConfig:
    rule_id: str
    dataset: str
    column_name: Optional[str]
    check_type: str
    sub_category: Optional[str]
    threshold_id: str
    severity: str
    action: str
    enabled: bool
    parameters: Dict[str, Any] = field(default_factory=dict)
    description: Optional[str] = None


@dataclass(frozen=True)
class ThresholdConfig:
    threshold_id: str
    threshold_type: str
    warning_threshold: Optional[float]
    error_threshold: Optional[float]
    comparison_operator: str


@dataclass
class DQCheckResult:
    rule_id: str
    dataset: str
    column_name: Optional[str]
    check_type: str
    sub_category: Optional[str]
    total_records: int
    failed_records: int
    failure_percentage: float
    failed_records_df: Optional[DataFrame] = None
    message: Optional[str] = None


@dataclass(frozen=True)
class EvaluationResult:
    status: str
    message: str


@dataclass
class DatasetExecutionContext:
    """
    Runtime context required to execute DQM for one dataset.

    The context contains the physical source DataFrame and any
    reference DataFrames required by relationship checks.

    Example:

        dataset = STUDY
        dataframe = source_1.study
        runtime_context = {
            "datasets": {
                "COUNTRY": source_1.country
            }
        }

    The context is created by DQMOrchestrator before parallel
    execution starts.
    """

    dataset_config: DatasetConfig
    dataframe: DataFrame
    runtime_context: Dict[str, Any] = field(default_factory=dict)
    execution_id: Optional[str] = None
    thresholds: Optional[Dict[str, ThresholdConfig]] = None