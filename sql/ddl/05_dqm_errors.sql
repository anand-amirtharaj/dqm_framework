create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_errors
(
    error_id        string not null,
    execution_id    string not null,
    rule_id         string not null,
    dataset         string not null,
    column_name     string,
    check_type      string not null,
    sub_category    string,
    error_type      string,
    error_details   string,
    created_ts      timestamp
)
using delta;