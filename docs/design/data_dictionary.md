# Logical Design & Field Mapping – HotelGuard (3NF)

## Raw-to-3NF Mapping & Phase IV Cleaning Checklist
- `hotel` -> `HOTELS.hotel_name` & `HOTELS.property_type` (trim text; convert to `NUMBER` FK `hotel_id` in Phase IV)
- `arrival_date_year` + `arrival_date_month` + `arrival_date_day_of_month` -> `BOOKINGS.arrival_date` (combine and convert text/numbers to `DATE` in Phase IV)
- `lead_time` -> `BOOKINGS.lead_time` (verify non-negative integer; convert to `NUMBER` in Phase IV)
- `stays_in_weekend_nights` + `stays_in_week_nights` -> `BOOKINGS.stay_nights` (sum nights; convert to `NUMBER` in Phase IV)
- `adr` -> `BOOKINGS.adr` (clean invalid/negative rates; convert to `NUMBER` in Phase IV)
- `booking_changes` -> `BOOKINGS.booking_changes` (convert to `NUMBER` in Phase IV)
- `previous_cancellations` / `previous_bookings_not_canceled` -> `GUESTS.prior_cancellations` / `GUESTS.prior_kept_bookings` (convert to `NUMBER` in Phase IV)
- `reservation_status` & `reservation_status_date` -> `BOOKINGS.booking_status` & `BOOKINGS.status_date` (standardize status values and convert date in Phase IV)

## Logical Data Dictionary
- **HOTELS:** `hotel_id` (PK, required, unique), `hotel_name` (required, unique), `property_type` (required, not unique), `location_region` (required, not unique).
- **GUESTS:** `guest_id` (PK, required, unique), `guest_code` (required, unique), `customer_type` (required, not unique), `is_repeated_guest` (required, not unique), `prior_cancellations` (required, not unique), `prior_kept_bookings` (required, not unique).
- **BOOKINGS:** `booking_id` (PK, required, unique), `hotel_id` (FK to `HOTELS`, required, not unique), `guest_id` (FK to `GUESTS`, required, not unique), `arrival_date` (required, not unique), `lead_time` (required, not unique), `stay_nights` (required, not unique), `booking_changes` (required, not unique), `adr` (required, not unique), `booking_status` (required, not unique), `status_date` (required, not unique), `fraud_risk_score` (optional, not unique).
- **HOLIDAYS:** `holiday_id` (PK, required, unique), `holiday_date` (required, unique), `holiday_name` (required, not unique).
- **BOOKING_AUDIT_LOG:** `audit_id` (PK, required, unique), `booking_id` (optional FK to `BOOKINGS`, not unique), `db_user` (required, not unique), `event_timestamp` (required, not unique), `table_name` (required, not unique), `operation_type` (required, not unique), `decision_status` (required, not unique), `reason_text` (required, not unique).
