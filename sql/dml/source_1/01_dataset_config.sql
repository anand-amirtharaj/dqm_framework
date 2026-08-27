-- Source 1 contains the non-master representations of the business entities.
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
('STUDY', '<source_1_catalog>', '<source_1_schema>', 'STUDY', TRUE, TRUE, 10, 'Study atomic dataset from source_1', 'DQM_ADMIN', current_timestamp()),
('SITE', '<source_1_catalog>', '<source_1_schema>', 'SITE', TRUE, TRUE, 20, 'Site atomic dataset from source_1', 'DQM_ADMIN', current_timestamp()),
('INVESTIGATOR', '<source_1_catalog>', '<source_1_schema>', 'INVESTIGATOR', TRUE, TRUE, 30, 'Investigator atomic dataset from source_1', 'DQM_ADMIN', current_timestamp());
