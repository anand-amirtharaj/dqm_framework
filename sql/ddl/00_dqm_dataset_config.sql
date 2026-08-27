CREATE TABLE IF NOT EXISTS
<dqm_catalog>.<dqm_schema>.dqm_dataset_config
(
    dataset STRING NOT NULL,
    catalog STRING NOT NULL,
    schema STRING NOT NULL,
    table_name STRING NOT NULL,
    active_flag BOOLEAN NOT NULL,
    execution_enabled BOOLEAN NOT NULL,
    execution_order INT,
    description STRING,
    created_by STRING NOT NULL,
    created_ts TIMESTAMP NOT NULL
)
using delta;