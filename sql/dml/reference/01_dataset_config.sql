-- COUNTRY is a reference-only dataset. It is loaded by relationship rules
-- but is not independently executed by dqm_runner.py.
INSERT INTO <dqm_catalog>.<dqm_schema>.dqm_dataset_config
(
    dataset,
    catalog,
    schema,
    table_name,
    active_flag,
    execution_enabled,
    execution_order,
    description,
    created_by,
    created_ts
)
VALUES
(
    'COUNTRY',
    '<source_catalog>',
    '<source_schema>',
    'COUNTRY',
    TRUE,
    FALSE,
    900,
    'Shared reference dataset used by source_1 and source_2 relationship checks',
    'DQM_ADMIN',
    current_timestamp()
);
