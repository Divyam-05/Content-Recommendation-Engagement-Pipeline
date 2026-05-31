-- =====================================================
-- Engagement Analytics Queries
-- Source tables: watch_history, titles
-- =====================================================

-- 1. User Engagement Segments (Churn)
-- Active:  watched in the last 7 days
-- At Risk: watched 8-30 days ago
-- Dormant: no activity in 30+ days
WITH UserLastSeen AS (
    SELECT
        user_id,
        MAX(DATE(watch_date)) AS last_watch_date,
        COUNT(*)              AS total_views,
        AVG(completion_pct)   AS avg_completion
    FROM watch_history
    GROUP BY user_id
)
SELECT
    user_id,
    last_watch_date,
    CASE
        WHEN last_watch_date >= DATE('now', '-7 days')  THEN 'Active'
        WHEN last_watch_date >= DATE('now', '-30 days') THEN 'At Risk'
        ELSE 'Dormant'
    END AS user_segment,
    total_views,
    ROUND(avg_completion, 2) AS avg_completion
FROM UserLastSeen;


-- 2. Recommendation Uplift
-- Compares engagement for recommendation-driven vs organic streams.
SELECT
    referral_source,
    COUNT(*)                              AS total_streams,
    ROUND(AVG(completion_pct) * 100, 2)   AS avg_completion_rate,
    ROUND(AVG(watch_duration_min), 2)     AS avg_watch_time_min
FROM watch_history
GROUP BY referral_source;


-- 3. Top Performing Genres by Retention
SELECT
    t.listed_in                           AS genre_raw,
    COUNT(w.show_id)                      AS total_views,
    ROUND(AVG(w.completion_pct) * 100, 1) AS retention_rate
FROM watch_history w
JOIN titles t ON w.show_id = t.show_id
GROUP BY t.listed_in
HAVING total_views > 50
ORDER BY retention_rate DESC
LIMIT 10;
