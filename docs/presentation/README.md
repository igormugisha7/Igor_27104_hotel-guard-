
# HotelGuard: Hotel Booking Security and Fraud Monitor

- **Name:** Mugisha Igor
- **Student ID:** 27104
- **Group:** D
- **Course:** INSY 8311 – Database Development with PL/SQL (AUCA)
- **Instructor:** Eric Maniraguha

## Problem Statement
Hotels lose revenue to fake or risky bookings, suspicious cancellations, and unauthorized edits, often without a clear audit trail showing who changed what and when.

## Objectives
- **Main Objective:** Build an Oracle PL/SQL database that audits booking changes, enforces business and schedule rules, scores booking risk, and supports security monitoring.
- **Specific Objectives:**
  1. Design normalized relational tables (3NF) for hotel bookings, guests, holidays, and audit logs.
  2. Implement PL/SQL procedures, functions, packages, cursors, and window functions.
  3. Enforce weekday/holiday and out-of-hours rules via triggers and record allowed/denied actions in an audit log.
  4. Provide security monitoring and live SQL/PL/SQL demonstrations.

## Data Source
- **Dataset:** Hotel Booking Demand (`jessemostipak/hotel-booking-demand` on Kaggle)[cite: 8]

## Innovation
- **Track:** Security Monitoring — monitoring audit logs, denied operations, and database health[cite: 5, 25].

## Planned Tables & PL/SQL Features
- **Planned Tables:** `HOTELS`, `GUESTS`, `BOOKINGS`, `HOLIDAYS`, `BOOKING_AUDIT_LOG`[cite: 8, 21]
- **Planned PL/SQL Features:** Procedures and functions for booking and risk logic, a package, explicit cursors with bulk operations, window functions, exception handling, and triggers with audit logging[cite: 18, 21].

## References (APA)
- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- Mostipak, J. (2019). *Hotel booking demand* [Dataset]. Kaggle. https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
