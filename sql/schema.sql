CREATE TABLE IF NOT EXISTS locations (
    location_id VARCHAR(50) PRIMARY KEY,
    location_name VARCHAR(255) NOT NULL,
    latitude DECIMAL(10, 6) NOT NULL,
    longitude DECIMAL(10, 6) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS traffic_records (
    record_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    location_id VARCHAR(50) NOT NULL,
    observed_at TIMESTAMP NOT NULL,
    traffic_volume INT NOT NULL CHECK (traffic_volume >= 0),
    avg_speed_kmph DECIMAL(8, 2) NOT NULL CHECK (avg_speed_kmph >= 0),
    road_capacity INT NOT NULL CHECK (road_capacity > 0),
    accident_count INT NOT NULL DEFAULT 0 CHECK (accident_count >= 0),
    weather_condition VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_traffic_record UNIQUE (location_id, observed_at),
    INDEX idx_traffic_records_location_time (location_id, observed_at),
    INDEX idx_traffic_records_observed_at (observed_at),
    CONSTRAINT fk_traffic_records_location
        FOREIGN KEY (location_id) REFERENCES locations(location_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS congestion_scores (
    score_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    record_id BIGINT NOT NULL,
    congestion_score DECIMAL(6, 2) NOT NULL CHECK (congestion_score BETWEEN 0 AND 100),
    severity_label VARCHAR(20) NOT NULL,
    calculated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_congestion_record UNIQUE (record_id),
    INDEX idx_congestion_scores_severity (severity_label),
    CONSTRAINT fk_congestion_scores_record
        FOREIGN KEY (record_id) REFERENCES traffic_records(record_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS prediction_results (
    prediction_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    location_id VARCHAR(50) NOT NULL,
    predicted_for TIMESTAMP NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    prediction_type VARCHAR(50) NOT NULL,
    predicted_value DECIMAL(12, 4) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_prediction_location_time (location_id, predicted_for),
    CONSTRAINT fk_prediction_location
        FOREIGN KEY (location_id) REFERENCES locations(location_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS ingestion_runs (
    run_id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    source_name VARCHAR(255) NOT NULL,
    started_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP,
    records_loaded INT NOT NULL DEFAULT 0,
    status VARCHAR(50) NOT NULL,
    raw_path TEXT
) ENGINE=InnoDB;
