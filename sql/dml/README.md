# DQM DML Structure

The DDL is shared and unchanged. DML is separated by responsibility and source system.

```text
sql/dml/
├── common/
│   ├── 01_check_definitions.sql
│   ├── 02_threshold_config.sql
│   └── 03_email_distribution.sql
├── reference/
│   └── 01_dataset_config.sql
├── source_1/
│   ├── 01_dataset_config.sql
│   └── 02_check_config.sql
└── source_2/
    ├── 01_dataset_config.sql
    └── 02_check_config.sql
```

## Source model

`STUDY` and `STUDY_MASTER` represent the same business entity but are independent DQM datasets because they originate from different source systems and may have different physical column names.

The same applies to `SITE` / `SITE_MASTER` and `INVESTIGATOR` / `INVESTIGATOR_MASTER`.

The framework does not normalize these names. Each dataset's rules reference the physical source columns exactly as they exist in that source.

## Execution

Run the common DML, reference DML, and both source DML sets once to populate the control tables. After that, the single `dqm_runner.py` executes all datasets with `execution_enabled = TRUE`.
