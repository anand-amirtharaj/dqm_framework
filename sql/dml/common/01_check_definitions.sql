INSERT INTO <dqm_catalog>.<dqm_schema>.dqm_check_definition
(
    check_type,
    sub_category,
    description,
    active_flag,
    created_by,
    created_ts
)
VALUES
('COMPLETENESS', 'NULL', 'Validates NULL values', TRUE, 'DQM_ADMIN', current_timestamp()),
('COMPLETENESS', 'BLANK', 'Validates blank values', TRUE, 'DQM_ADMIN', current_timestamp()),
('UNIQUENESS', 'DUPLICATE', 'Validates duplicate keys', TRUE, 'DQM_ADMIN', current_timestamp()),
('SCHEMA', 'COLUMN_EXISTS', 'Validates column existence', TRUE, 'DQM_ADMIN', current_timestamp()),
('SCHEMA', 'DATA_TYPE', 'Validates column data type', TRUE, 'DQM_ADMIN', current_timestamp()),
('VOLUME', 'RECORD_COUNT', 'Validates record volume', TRUE, 'DQM_ADMIN', current_timestamp()),
('RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'Validates referential integrity', TRUE, 'DQM_ADMIN', current_timestamp()),
('RELATIONSHIP', 'BUSINESS_RELATIONSHIP', 'Validates business relationship', TRUE, 'DQM_ADMIN', current_timestamp()),
('CUSTOM', 'CUSTOM_RULE', 'Executes a configured custom rule', TRUE, 'DQM_ADMIN', current_timestamp());
