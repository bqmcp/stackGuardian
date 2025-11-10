CREATE TABLE IF NOT EXISTS deployments(
    deployment_id PRIMARY KEY,
    service_name VARCHAR(255),
    deployment_timestamp TIMESTAMP,
    version VARCHAR(255),
    deployed_by VARCHAR(255),
    status VARCHAR(255)
)

CREATE TABLE IF NOT EXISTS deployments_metadata(
    environment VARCHAR(255),
    cpu VARCHAR(255),
    memory VARCHAR(255),
)

CREATE TABLE IF NOT EXISTS usage_events(
    event_id PRIMARY KEY,,
    user_id VARCHAR(255),
    service_name VARCHAR(255),
    usage_timestamp TIMESTAMP,
    action VARCHAR(255)
)