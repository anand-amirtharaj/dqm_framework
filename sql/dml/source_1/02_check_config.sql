-- Source 1 DQM rules.
-- These rules use the physical source_1 column names.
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
-- STUDY
('S1_STUDY_001', 'STUDY', 'STUDY_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'STUDY_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S1_STUDY_002', 'STUDY', 'STUDY_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'STUDY_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S1_STUDY_003', 'STUDY', 'STUDY_NAME', 'COMPLETENESS', 'BLANK', 'ONE_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'STUDY_NAME should not be blank', 'DQM_ADMIN', current_timestamp()),
('S1_STUDY_004', 'STUDY', 'COUNTRY_CODE', 'COMPLETENESS', 'NULL', 'TWO_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'COUNTRY_CODE completeness', 'DQM_ADMIN', current_timestamp()),
('S1_STUDY_005', 'STUDY', 'COUNTRY_CODE', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"COUNTRY","reference_column":"COUNTRY_CODE"}', 'COUNTRY_CODE must exist in COUNTRY', 'DQM_ADMIN', current_timestamp()),
('S1_STUDY_006', 'STUDY', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":100000}', 'STUDY record count monitoring', 'DQM_ADMIN', current_timestamp()),

-- SITE
('S1_SITE_001', 'SITE', 'SITE_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'SITE_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S1_SITE_002', 'SITE', 'SITE_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'SITE_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S1_SITE_003', 'SITE', 'STUDY_ID', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"STUDY","reference_column":"STUDY_ID"}', 'STUDY_ID must exist in STUDY', 'DQM_ADMIN', current_timestamp()),
('S1_SITE_004', 'SITE', 'COUNTRY_CODE', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"COUNTRY","reference_column":"COUNTRY_CODE"}', 'COUNTRY_CODE must exist in COUNTRY', 'DQM_ADMIN', current_timestamp()),
('S1_SITE_005', 'SITE', 'SITE_NAME', 'COMPLETENESS', 'BLANK', 'ONE_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'SITE_NAME should not be blank', 'DQM_ADMIN', current_timestamp()),
('S1_SITE_006', 'SITE', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":1000000}', 'SITE record count monitoring', 'DQM_ADMIN', current_timestamp()),

-- INVESTIGATOR
('S1_INV_001', 'INVESTIGATOR', 'INVESTIGATOR_ID', 'COMPLETENESS', 'NULL', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_ID must not be NULL', 'DQM_ADMIN', current_timestamp()),
('S1_INV_002', 'INVESTIGATOR', 'INVESTIGATOR_ID', 'UNIQUENESS', 'DUPLICATE', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_ID must be unique', 'DQM_ADMIN', current_timestamp()),
('S1_INV_003', 'INVESTIGATOR', 'SITE_ID', 'RELATIONSHIP', 'REFERENTIAL_INTEGRITY', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, '{"reference_dataset":"SITE","reference_column":"SITE_ID"}', 'SITE_ID must exist in SITE', 'DQM_ADMIN', current_timestamp()),
('S1_INV_004', 'INVESTIGATOR', 'INVESTIGATOR_NAME', 'COMPLETENESS', 'BLANK', 'ZERO_TOLERANCE', 'ERROR', 'FAIL', TRUE, NULL, 'INVESTIGATOR_NAME must not be blank', 'DQM_ADMIN', current_timestamp()),
('S1_INV_005', 'INVESTIGATOR', 'SPECIALIZATION', 'COMPLETENESS', 'BLANK', 'TWO_PERCENT', 'WARNING', 'CONTINUE', TRUE, NULL, 'SPECIALIZATION blank-rate monitoring', 'DQM_ADMIN', current_timestamp()),
('S1_INV_006', 'INVESTIGATOR', NULL, 'VOLUME', 'RECORD_COUNT', 'FIVE_PERCENT', 'WARNING', 'CONTINUE', TRUE, '{"expected_record_count":500000}', 'INVESTIGATOR record count monitoring', 'DQM_ADMIN', current_timestamp());
