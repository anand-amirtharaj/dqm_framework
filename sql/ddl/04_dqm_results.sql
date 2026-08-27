create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_results
(
    execution_id        string not null,
    rule_id             string not null,
    dataset             string not null,
    column_name         string,
    check_type          string not null,
    sub_category        string,
    total_records       bigint,
    failed_records      bigint,
    failure_percentage  decimal(18,6),
    threshold_id        string,
    applied_threshold   decimal(18,6),
    severity            string,
    action              string,
    status              string not null,
    message             string,
    execution_start_ts  timestamp,
    execution_end_ts    timestamp,
    created_ts          timestamp
)
using delta;