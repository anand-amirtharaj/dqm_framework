-- Source 2 contains the master representations of the same business entities.
-- The datasets remain separate because their physical schemas and keys differ.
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
('STUDY_MASTER', '<source_2_catalog>', '<source_2_schema>', 'STUDY_MASTER', TRUE, TRUE, 110, 'Study master dataset from source_2', 'DQM_ADMIN', current_timestamp()),
('SITE_MASTER', '<source_2_catalog>', '<source_2_schema>', 'SITE_MASTER', TRUE, TRUE, 120, 'Site master dataset from source_2', 'DQM_ADMIN', current_timestamp()),
('INVESTIGATOR_MASTER', '<source_2_catalog>', '<source_2_schema>', 'INVESTIGATOR_MASTER', TRUE, TRUE, 130, 'Investigator master dataset from source_2', 'DQM_ADMIN', current_timestamp());
