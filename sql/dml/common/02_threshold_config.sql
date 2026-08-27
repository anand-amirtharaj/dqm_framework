INSERT INTO <dqm_catalog>.<dqm_schema>.dqm_threshold_config
(
    threshold_id,
    threshold_type,
    warning_threshold,
    error_threshold,
    comparison_operator,
    description,
    active_flag,
    created_by,
    created_ts
)
VALUES
('ZERO_TOLERANCE', 'PERCENTAGE', 0, 0, 'GT', 'Any failure is a breach', TRUE, 'DQM_ADMIN', current_timestamp()),
('ONE_PERCENT', 'PERCENTAGE', 1, 1, 'GT', 'Failure percentage greater than 1%', TRUE, 'DQM_ADMIN', current_timestamp()),
('TWO_PERCENT', 'PERCENTAGE', 2, 2, 'GT', 'Failure percentage greater than 2%', TRUE, 'DQM_ADMIN', current_timestamp()),
('FIVE_PERCENT', 'PERCENTAGE', 5, 5, 'GT', 'Failure percentage greater than 5%', TRUE, 'DQM_ADMIN', current_timestamp());
