create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_check_config
(
    rule_id         string not null,
    dataset         string not null,
    column_name     string,
    check_type      string not null,
    sub_category    string,
    threshold_id    string,
    severity        string not null,
    action          string not null,
    enabled_flag    boolean not null,
    parameters      string,
    description     string,
    created_by      string,
    created_ts      timestamp,
    updated_by      string,
    updated_ts       timestamp
)
using delta;