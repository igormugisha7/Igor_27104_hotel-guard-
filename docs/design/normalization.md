# Normalization (UNF to 3NF) – HotelGuard

## UNF (Unnormalized Form)
Raw reservation rows repeat hotel, guest, stay, and status fields in a single flat structure with separate year/month/day date columns.
- Sample Row 1: `City Hotel | 342 | 2015 | July | 1 | 0 | 0 | 75.0 | Check-Out`
- Sample Row 2: `Resort Hotel | 737 | 2015 | July | 1 | 0 | 0 | 116.0 | Check-Out`
- Sample Row 3: `City Hotel | 45 | 2015 | August | 14 | 1 | 2 | 98.5 | Canceled`

## 1NF (First Normal Form)
Each column holds a single atomic value and arrival dates are represented as single dates rather than split year/month/day columns.
- Removing split date parts and multi-value/repeating fields ensures every cell is atomic.

## 2NF (Second Normal Form)
Attributes that belong to the hotel property or guest profile rather than an individual booking event are separated so non-key attributes depend on the full entity key.
- Moving hotel attributes (`hotel_name`, `property_type`, `location_region`) into `HOTELS` removes attributes that do not depend solely on a booking event.
- Moving guest history metrics (`customer_type`, `is_repeated_guest`, `prior_cancellations`, `prior_kept_bookings`) into `GUESTS` separates guest profile attributes from single reservations.

## 3NF (Third Normal Form)
Transitive dependencies between non-key attributes are removed so every column depends only on its table's primary key:
- `HOTELS (hotel_id, hotel_name, property_type, location_region)`
- `GUESTS (guest_id, guest_code, customer_type, is_repeated_guest, prior_cancellations, prior_kept_bookings)`
- `BOOKINGS (booking_id, hotel_id, guest_id, arrival_date, lead_time, stay_nights, booking_changes, adr, booking_status, status_date, fraud_risk_score)`
- `HOLIDAYS (holiday_id, holiday_date, holiday_name)`
- `BOOKING_AUDIT_LOG (audit_id, booking_id, db_user, event_timestamp, table_name, operation_type, decision_status, reason_text)`
