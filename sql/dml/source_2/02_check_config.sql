-- Source 2 DQM rules.
-- These rules use the physical source_2 column names.
-- Note that STUDY_MASTER and STUDY are different datasets even though
-- they represent the same business entity.
INSERT INTO <dqm_catalog>.<dqm_schema>.dqm_check_config
(
    rule_id,
    dataset,
    column_name,
    check_type,
    sub_category,
    threshold_id,
    severity,
    action,
    enabled_flag,
    parameters,
    description,
    created_by,
    created_ts
)
VALUES
-- STUDY_MASTER
('S2_STUDY_001', 'STUDY_MASTER', 'STUDY_MASTER_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'STUDY_MASTER_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S2_STUDY_002', 'STUDY_MASTER', 'STUDY_MASTER_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'STUDY_MASTER_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S2_STUDY_003', 'STUDY_MASTER', 'STUDY_NAME', 'COMPLETENESS', 'BLANK', 'ONE_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'STUDY_NAME should not be blank', 'DQM_ADMIN', current_timestamp()),
('S2_STUDY_004', 'STUDY_MASTER', 'COUNTRY_CODE', 'COMPLETENESS', 'NULL', 'TWO_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'COUNTRY_CODE completeness', 'DQM_ADMIN', current_timestamp()),
('S2_STUDY_005', 'STUDY_MASTER', 'COUNTRY_CODE', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"COUNTRY","reference_column":"COUNTRY_CODE"}', 'COUNTRY_CODE must exist in COUNTRY', 'DQM_ADMIN', current_timestamp()),
('S2_STUDY_006', 'STUDY_MASTER', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":100000}', 'STUDY_MASTER record count monitoring', 'DQM_ADMIN', current_timestamp()),

-- SITE_MASTER
('S2_SITE_001', 'SITE_MASTER', 'SITE_MASTER_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'SITE_MASTER_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S2_SITE_002', 'SITE_MASTER', 'SITE_MASTER_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'SITE_MASTER_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S2_SITE_003', 'SITE_MASTER', 'STUDY_MASTER_ID', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"STUDY_MASTER","reference_column":"STUDY_MASTER_ID"}', 'STUDY_MASTER_ID must exist in STUDY_MASTER', 'DQM_ADMIN', current_timestamp()),
('S2_SITE_004', 'SITE_MASTER', 'COUNTRY_CODE', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"COUNTRY","reference_column":"COUNTRY_CODE"}', 'COUNTRY_CODE must exist in COUNTRY', 'DQM_ADMIN', current_timestamp()),
('S2_SITE_005', 'SITE_MASTER', 'SITE_NAME', 'COMPLETENESS', 'BLANK', 'ONE_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'SITE_NAME should not be blank', 'DQM_ADMIN', current_timestamp()),
('S2_SITE_006', 'SITE_MASTER', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":1000000}', 'SITE_MASTER record count monitoring', 'DQM_ADMIN', current_timestamp()),

-- INVESTIGATOR_MASTER
('S2_INV_001', 'INVESTIGATOR_MASTER', 'INVESTIGATOR_MASTER_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_MASTER_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S2_INV_002', 'INVESTIGATOR_MASTER', 'INVESTIGATOR_MASTER_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_MASTER_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S2_INV_003', 'INVESTIGATOR_MASTER', 'SITE_MASTER_ID', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"SITE_MASTER","reference_column":"SITE_MASTER_ID"}', 'SITE_MASTER_ID must exist in SITE_MASTER', 'DQM_ADMIN', current_timestamp()),
('S2_INV_004', 'INVESTIGATOR_MASTER', 'INVESTIGATOR_NAME', 'COMPLETENESS', 'BLANK', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_NAME must not be blank', 'DQM_ADMIN', current_timestamp()),
('S2_INV_005', 'INVESTIGATOR_MASTER', 'SPECIALIZATION', 'COMPLETENESS', 'BLANK', 'TWO_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'SPECIALIZATION blank-rate monitoring', 'DQM_ADMIN', current_timestamp()),
('S2_INV_006', 'INVESTIGATOR_MASTER', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":500000}', 'INVESTIGATOR_MASTER record count monitoring', 'DQM_ADMIN', current_timestamp());
