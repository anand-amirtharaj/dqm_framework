"""Single DQM runner for all configured source datasets.

This is the only execution notebook required for the framework.
Dataset-specific rules, thresholds, physical table names, and source-specific
column names are stored in the DQM control tables.
"""

from dqm.orchestrator.dqm_orchestrator import DQMOrchestrator


# ============================================================
# DQM CONTROL CONFIGURATION
# ============================================================

DQM_CATALOG = "<dqm_catalog>"
DQM_SCHEMA = "<dqm_schema>"

# None = run every active + execution-enabled dataset.
# Use a list only for targeted validation during development/testing.
RUN_DATASETS = None

# ------------------------------------------------------------
# Dataset-level parallelism
# ------------------------------------------------------------
#
# At most this many datasets will execute concurrently.
#
# Example:
#
#   5 means:
#
#       STUDY              ─┐
#       SITE                │
#       INVESTIGATOR        ├── running concurrently
#       STUDY_MASTER        │
#       SITE_MASTER        ─┘
#
#       Additional datasets wait until one execution slot
#       becomes available.
#
MAX_PARALLEL_DATASETS = 5

# Examples:
# RUN_DATASETS = ["STUDY"]
# RUN_DATASETS = ["STUDY_MASTER"]
# RUN_DATASETS = ["STUDY", "STUDY_MASTER", "SITE", "SITE_MASTER"]


# ============================================================
# INITIALIZE FRAMEWORK
# ============================================================

dqm = DQMOrchestrator(
    spark=spark,
    catalog=DQM_CATALOG,
    schema=DQM_SCHEMA,
    max_parallel_datasets=MAX_PARALLEL_DATASETS,
)


# ============================================================
# EXECUTE DQM
# ============================================================

result = dqm.run_batch(
    datasets=RUN_DATASETS
)


# ============================================================
# PRINT BATCH SUMMARY
# ============================================================

print("=" * 80)
print("DQM EXECUTION SUMMARY")
print("=" * 80)
print(f"Execution ID       : {result['execution_id']}")
print(f"Status             : {result['status']}")
print(f"Datasets Executed  : {result['datasets_executed']}")
print(f"Datasets Failed    : {result['datasets_failed']}")
print(f"Datasets Warning   : {result['datasets_warning']}")
print(f"Max Parallel       : {MAX_PARALLEL_DATASETS}")
print("=" * 80)

for dataset_result in result.get("results", []):

    print(
        f"{dataset_result['dataset']:<25} "
        f"{dataset_result['status']:<6} "
        f"rules={dataset_result['rules_executed']} "
        f"failed={dataset_result['rules_failed']} "
        f"warning={dataset_result['rules_warning']}"
    )


# ============================================================
# DOWNSTREAM GATE
# ============================================================

if result["status"] == "FAIL":

    raise RuntimeError(
        "DQM batch failed. Silver processing must not continue."
    )

print(
    "DQM completed successfully. "
    "Downstream processing may continue."
)