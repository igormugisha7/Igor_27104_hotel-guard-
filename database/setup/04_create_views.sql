-- ============================================================================
-- Student Name : Mugisha Igor
-- Student ID   : 27104
-- Group        : Group D
-- Project      : HotelGuard
-- Phase        : III/V - Reporting Views
-- ============================================================================

CREATE OR REPLACE VIEW v_hg_room_occupancy AS
SELECT r.room_id,
       r.room_number,
       r.floor_num,
       r.room_type,
       r.nightly_rate,
       r.status AS room_status,
       COUNT(s.stay_id) AS total_stays
FROM hg_rooms r
LEFT JOIN hg_stays s ON r.room_id = s.room_id
GROUP BY r.room_id, r.room_number, r.floor_num, r.room_type, r.nightly_rate, r.status;

CREATE OR REPLACE VIEW v_hg_audit_summary AS
SELECT table_name,
       dml_type,
       status,
       COUNT(*) AS event_count,
       MAX(action_date) AS last_event_date
FROM hg_audit_log
GROUP BY table_name, dml_type, status;
