# HotelGuard: Hotel Booking Security and Fraud Monitor

**Author:** Mugisha Igor (ID: 27104) | **Group:** D | **Course:** INSY 8311 – Database Development with PL/SQL (AUCA)

## Problem Statement
Hotels lose revenue to fake or high-risk reservations, suspicious cancellations, and unauthorized booking edits. Many reservation workflows lack a reliable database audit trail that records who made changes, when changes occurred, or whether an action violated operational rules.

## Proposed Solution
HotelGuard is an Oracle relational database and PL/SQL system that organizes hotel reservation records into normalized tables, evaluates booking cancellation/fraud risk, enforces booking modification and time-based restriction rules via triggers, and logs every allowed or denied attempt in an audit log.

## Data Source
This project uses the **Hotel Booking Demand** dataset (`jessemostipak/hotel-booking-demand` on Kaggle), which contains real hotel booking records—including lead time, booking changes, average daily rate, and reservation status—without personally identifiable information and supports educational use.

## Planned Tables
- `HOTELS`: Stores hotel property details (`hotel_id`, `hotel_name`, `property_type`, `location_region`).
- `GUESTS`: Stores anonymized guest profile and historical booking/cancellation counts (`guest_id`, `guest_code`, `customer_type`, `is_repeated_guest`, `prior_cancellations`, `prior_kept_bookings`).
- `BOOKINGS`: Stores reservation records, stay details, status, and risk score (`booking_id`, `hotel_id`, `guest_id`, `arrival_date`, `lead_time`, `stay_nights`, `booking_changes`, `adr`, `booking_status`, `status_date`, `fraud_risk_score`).
- `HOLIDAYS`: Stores public holiday dates used by schedule restriction checks (`holiday_id`, `holiday_date`, `holiday_name`).
- `BOOKING_AUDIT_LOG`: Stores every attempted operation and outcome (`audit_id`, `booking_id`, `db_user`, `event_timestamp`, `table_name`, `operation_type`, `decision_status`, `reason_text`).

## Planned PL/SQL Features
- **Procedures & Functions:** Handle booking creation/status updates, calculate fraud/cancellation risk scores, and check weekday/holiday rules.
- **Package:** Groups related booking security and risk routines with private helper logic.
- **Explicit Cursors & Bulk Processing:** Process batches of booking records efficiently using cursors and bulk operations.
- **Window Functions:** Rank risky bookings, compare consecutive changes/periods, and compute running totals.
- **Exception Handling & Transactions:** Use predefined and custom exceptions, clear error messages, and transaction control (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).
- **Triggers & Auditing:** Enforce business and weekday/holiday rules and write allowed/denied actions to the audit log.

## Innovation
The innovation layer uses **Security Monitoring** connected to the Oracle PDB to track audit log activity, denied operations, high-risk reservations, and database health.

## References (APA)
- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- Mostipak, J. (2019). *Hotel booking demand* [Dataset]. Kaggle. https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Oracle Corporation. (n.d.). *Oracle Database PL/SQL Language Reference*. https://docs.oracle.com/
```[cite: 3, 4, 5, 8, 9, 18, 20, 21, 25]

<ElicitationsGroup message="What do you want to tackle next?">
  <Elicitation label="Get Phase 0 slide text" query="Give me simple text for each slide of the Phase 0 presentation so I can make the slides."/>
  <Elicitation label="Start Phase I diagram" query="I finished Phase 0. Guide me step by step on Phase I and the swimlane diagram."/>
  <Elicitation label="Move to Phase III SQL" query="Skip ahead and show me how to run the Phase III PDB creation scripts in Oracle."/>
</ElicitationsGroup>
