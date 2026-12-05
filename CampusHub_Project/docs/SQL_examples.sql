-- Event popularity
SELECT e.title,COUNT(r.registration_id) registrations
FROM events e LEFT JOIN event_registrations r
ON e.event_id=r.event_id AND r.status='registered'
GROUP BY e.event_id ORDER BY registrations DESC;

-- User participation history
SELECT u.full_name,e.title,r.registered_at,r.status
FROM users u JOIN event_registrations r ON r.user_id=u.user_id
JOIN events e ON e.event_id=r.event_id WHERE u.user_id=1;

-- Remaining seats
SELECT e.title,e.capacity-COUNT(r.registration_id) remaining
FROM events e LEFT JOIN event_registrations r
ON r.event_id=e.event_id AND r.status='registered'
WHERE e.status='published' GROUP BY e.event_id HAVING remaining>0;
