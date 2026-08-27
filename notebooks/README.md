# DQM Runner

There is intentionally **one execution notebook** for the entire framework: `dqm_runner.py`.

Do not create one notebook per dataset.

The runner reads dataset and rule configuration from the DQM control tables. The same Python code executes:

- `STUDY`
- `SITE`
- `INVESTIGATOR`
- `STUDY_MASTER`
- `SITE_MASTER`
- `INVESTIGATOR_MASTER`
- and the future 70–100+ datasets

## Normal execution

Set:

```python
RUN_DATASETS = None
```

The framework then discovers every active dataset with `execution_enabled = TRUE` from `dqm_dataset_config` and runs them in `execution_order`.

## Targeted execution

For development or troubleshooting only:

```python
RUN_DATASETS = ["STUDY_MASTER"]
```

or:

```python
RUN_DATASETS = [
    "STUDY",
    "STUDY_MASTER",
    "SITE",
    "SITE_MASTER",
]
```

No rules are written in the notebook.

## Source-specific schemas

`STUDY` and `STUDY_MASTER` can represent the same business entity while having different physical column names:

```text
STUDY
  STUDY_ID

STUDY_MASTER
  STUDY_MASTER_ID
```

Each dataset has its own entries in `dqm_check_config`, so the check engine simply evaluates the configured physical column.

The same pattern applies to `SITE` / `SITE_MASTER` and `INVESTIGATOR` / `INVESTIGATOR_MASTER`.
