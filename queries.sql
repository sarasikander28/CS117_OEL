-- Query 1: Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Query 2: How many devices are in each status category?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY device_count DESC, status;

-- Query 3: Which devices are assigned to individual users vs. shared lab/storage locations?
SELECT device_id, device_type, status, assigned_to
FROM devices
WHERE assigned_to NOT LIKE 'Lab %' AND assigned_to != 'Store'
ORDER BY assigned_to;
