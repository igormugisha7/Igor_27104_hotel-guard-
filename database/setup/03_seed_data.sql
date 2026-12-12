
-- ============================================================================
-- Student Name : Mugisha Igor
-- Student ID   : 27104
-- Group        : Group D
-- Project      : HotelGuard
-- Phase        : IV - Cleaning and Initial Seed Data
-- ============================================================================

INSERT INTO hg_rooms (room_number, floor_num, room_type, nightly_rate, status)
VALUES ('101', 1, 'STANDARD', 45.00, 'AVAILABLE');

INSERT INTO hg_rooms (room_number, floor_num, room_type, nightly_rate, status)
VALUES ('201', 2, 'DELUXE', 90.00, 'OCCUPIED');

INSERT INTO hg_rooms (room_number, floor_num, room_type, nightly_rate, status)
VALUES ('301', 3, 'SUITE', 160.00, 'AVAILABLE');

INSERT INTO hg_guests (full_name, id_number, phone)
VALUES ('Aline Uwimana', 'NID-RW-1001', '+250780000001');

INSERT INTO hg_guests (full_name, id_number, phone)
VALUES ('Eric Habimana', 'NID-RW-1002', '+250780000002');

INSERT INTO hg_stays (room_id, guest_id, check_in_date, check_out_date, stay_status)
SELECT r.room_id, g.guest_id, TRUNC(SYSDATE) - 1, NULL, 'ACTIVE'
FROM hg_rooms r, hg_guests g
WHERE r.room_number = '201' AND g.id_number = 'NID-RW-1001';

INSERT INTO hg_security_logs (room_id, event_type, severity, notes)
SELECT room_id, 'KEYCARD_SCAN', 'INFO', 'Initial seed access event'
FROM hg_rooms WHERE room_number = '201';

COMMIT;
