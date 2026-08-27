INSERT INTO <dqm_catalog>.<dqm_schema>.dqm_email_distribution
(
    distribution_id,
    dataset,
    notification_type,
    email_address,
    active_flag,
    created_by,
    created_ts
)
VALUES
('DIST-001', NULL, 'DQM_FAILURE', 'replace-with-dqm-distribution@example.com', TRUE, 'DQM_ADMIN', current_timestamp());

-- Add dataset-specific recipients by populating the dataset column.
-- Example:
-- ('DIST-002', 'STUDY_MASTER', 'DQM_FAILURE', 'study-owner@example.com', TRUE, 'DQM_ADMIN', current_timestamp())
