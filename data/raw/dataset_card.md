# Dataset Card – Hotel Booking Demand

- **Source Link:** https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Licence:** CC0 / Public Domain educational dataset on Kaggle (no real-person PII)
- **Format & Size:** CSV (`hotel_bookings.csv`), 600 records (32 columns; working extract of the 119,390-row dataset)
- **Date Collected:** December 12, 2026
- **What One Record Represents:** One hotel reservation record containing hotel type, cancellation flag, lead time, arrival date parts, stay nights, guest counts, market segment, prior booking history, room types, booking changes, deposit type, average daily rate (`adr`), and reservation status.

## Raw Data Quality Counts (Before Phase IV Cleaning)
- **Total records:** 600 rows
- **Duplicate rows:** 15 exact duplicate rows
- **Missing values:**
  - `children`: 4 missing values
  - `country`: 21 missing values
  - `agent`: 90 missing values
  - `company`: 547 missing values
- **Formatting & type issues:**
  - **Split date fields:** Arrival dates are stored across 3 separate columns (`arrival_date_year`, `arrival_date_month`, `arrival_date_day_of_month`) instead of a single `DATE` column, and `reservation_status_date` is stored as text.
  - **Casing & trailing spaces:** 19 rows in `hotel` appear as `'city hotel  '` instead of `'City Hotel'`.
  - **Invalid / zero rates:** 4 rows in `adr` have `<= 0` values (including 1 negative value of `-6.38`).
