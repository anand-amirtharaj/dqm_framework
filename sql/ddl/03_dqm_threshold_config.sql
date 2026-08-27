create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_threshold_config
(
    threshold_id        string not null,
    threshold_type      string not null,
    warning_threshold   decimal(18,6),
    error_threshold     decimal(18,6),
    comparison_operator string not null,
    description         string,
    active_flag         boolean not null,
    created_by          string,
    created_ts          timestamp,
    updated_by          string,
    updated_ts          timestamp
)
using delta;