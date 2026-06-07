-- Peak traffic hours
SELECT EXTRACT(HOUR FROM observed_at) AS hour_of_day,
       AVG(traffic_volume) AS avg_volume,
       AVG(cs.congestion_score) AS avg_congestion
FROM traffic_records tr
JOIN congestion_scores cs ON cs.record_id = tr.record_id
GROUP BY hour_of_day
ORDER BY avg_congestion DESC;

-- Most congested locations
SELECT l.location_name,
       AVG(cs.congestion_score) AS avg_congestion,
       AVG(tr.avg_speed_kmph) AS avg_speed,
       SUM(tr.accident_count) AS total_accidents
FROM traffic_records tr
JOIN locations l ON l.location_id = tr.location_id
JOIN congestion_scores cs ON cs.record_id = tr.record_id
GROUP BY l.location_name
ORDER BY avg_congestion DESC;

-- Daily trend
SELECT DATE(observed_at) AS traffic_date,
       SUM(traffic_volume) AS total_volume,
       AVG(avg_speed_kmph) AS avg_speed
FROM traffic_records
GROUP BY traffic_date
ORDER BY traffic_date;

-- Future predictions
SELECT l.location_name,
       pr.predicted_for,
       pr.model_name,
       pr.prediction_type,
       pr.predicted_value
FROM prediction_results pr
JOIN locations l ON l.location_id = pr.location_id
ORDER BY pr.predicted_for, l.location_name;

