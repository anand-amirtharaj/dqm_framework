# Generic DQM Framework — Databricks / PySpark

## Purpose

A reusable, configuration-driven Data Quality Management framework for atomic source tables before Silver-layer transformation.

The framework is designed for many source datasets and uses one Python execution code base. Dataset-specific DQ logic is stored in database control tables rather than individual notebooks or dataset-specific Python classes.

## Core design

```text
Source tables
     |
     |  DQM control configuration
     v
+-------------------------------+
|        DQM ORCHESTRATOR       |
|                               |
|  ConfigLoader                 |
|  CheckEngine                  |
|  ThresholdEvaluator           |
|  ResultWriter                 |
|  ErrorWriter                  |
|  AlertService                 |
+---------------+---------------+
                |
       +--------+--------+
       |                 |
       v                 v
 DQM_RESULTS        DQM_ERRORS
```

## Source-specific datasets

A business entity can exist in multiple source systems with different physical schemas.

For example:

```text
Source 1                         Source 2
--------                         --------
STUDY                            STUDY_MASTER
  STUDY_ID                         STUDY_MASTER_ID

SITE                             SITE_MASTER
  SITE_ID                          SITE_MASTER_ID

INVESTIGATOR                     INVESTIGATOR_MASTER
  INVESTIGATOR_ID                  INVESTIGATOR_MASTER_ID
```

`STUDY` and `STUDY_MASTER` are therefore **different DQM datasets**, even though they represent the same business entity. The framework does not rename or normalize source columns. Each dataset's rules use its own physical column names.

## Project structure

```text
dqm_framework/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── README.md
│   └── dqm_runner.py
├── sql/
│   ├── ddl/                         # Shared control-table DDL; unchanged by source
│   │   ├── 00_dqm_dataset_config.sql
│   │   ├── 01_dqm_check_definition.sql
│   │   ├── 02_dqm_check_config.sql
│   │   ├── 03_dqm_threshold_config.sql
│   │   ├── 04_dqm_results.sql
│   │   ├── 05_dqm_errors.sql
│   │   └── 06_dqm_email_distribution.sql
│   └── dml/
│       ├── README.md
│       ├── common/
│       │   ├── 01_check_definitions.sql
│       │   ├── 02_threshold_config.sql
│       │   └── 03_email_distribution.sql
│       ├── reference/
│       │   └── 01_dataset_config.sql
│       ├── source_1/
│       │   ├── 01_dataset_config.sql
│       │   └── 02_check_config.sql
│       └── source_2/
│           ├── 01_dataset_config.sql
│           └── 02_check_config.sql
└── src/
    └── dqm/
        ├── alert/
        ├── checks/
        ├── config/
        ├── engine/
        ├── models/
        ├── orchestrator/
        └── writers/
```

## DDL versus DML

The DDL is shared. Adding another source system or another dataset does **not** require another control-table DDL.

DML is organized by source so developers can maintain rules for each source independently.

## Adding a new dataset

For a new source table:

1. Add one row to `dqm_dataset_config` in the appropriate source DML folder.
2. Add the dataset's rules to `dqm_check_config` in that source folder.
3. Reuse existing check types whenever possible.
4. Do not create a dataset-specific Python class.
5. Do not create a dataset-specific notebook.
6. Leave `dqm_runner.py` unchanged for normal execution.

For example, adding `PROTOCOL_MASTER` requires configuration only unless a genuinely new check type is needed.

## Current generic checks

- Completeness — NULL
- Completeness — BLANK
- Uniqueness — DUPLICATE
- Schema — COLUMN_EXISTS
- Schema — DATA_TYPE
- Volume — RECORD_COUNT
- Relationship — REFERENTIAL_INTEGRITY
- Relationship — BUSINESS_RELATIONSHIP
- Custom rule

## Execution behavior

`dqm_runner.py` calls:

```python
result = dqm.run_batch(datasets=None)
```

The orchestrator then:

1. Reads active and execution-enabled datasets.
2. Loads each physical table from `dqm_dataset_config`.
3. Loads rules for that logical dataset.
4. Discovers reference datasets from rule parameters.
5. Reuses cached DataFrames within the batch.
6. Executes generic check implementations.
7. Evaluates configured thresholds.
8. Writes `dqm_results`.
9. Writes row-level or dataset-level errors to `dqm_errors`.
10. Sends failure notifications.
11. Returns a batch status used as the downstream processing gate.

## Important principle

**One engine, many datasets, many rules.**

The dataset name identifies the source-specific physical dataset. The control-table configuration identifies the source-specific column names and business rules. The Python engine remains generic.
