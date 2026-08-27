create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_check_definition
(
    check_type      string not null,
    sub_category    string,
    description     string,
    active_flag     boolean not null,
    created_by      string,
    created_ts      timestamp,
    updated_by      string,
    updated_ts      timestamp
)
using delta;