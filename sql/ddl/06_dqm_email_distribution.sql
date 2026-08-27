create table if not exists
<dqm_catalog>.<dqm_schema>.dqm_email_distribution
(
    distribution_id   string not null,
    dataset           string,
    notification_type string not null,
    email_address     string not null,
    active_flag       boolean not null,
    created_by        string,
    created_ts        timestamp,
    updated_by        string,
    updated_ts        timestamp
)
using delta;