# HotelGuard

* **Student Name:** Mugisha Igor
* **Student ID:** 27104
* **Group:** Group D
* **Course:** INSY 8311 & Database Development with PL/SQL (Instructor: Eric Maniraguha, AUCA)
* **Environment:** Oracle Database 21c Express Edition (XE), Pluggable Database (PDB) `d_27104_igor_hotelguard_db`, Schema `igor_admin`
* **Repository:** `https://github.com/igormugisha7/Igor_27104_hotel-guard-`

---

## Overview & Problem Statement

HotelGuard is a rule-enforced hotel operations, stay management, room occupancy, and security audit database system built on Oracle 21c XE. Relying solely on application-level checks leaves room occupancy, stay records, and security logs vulnerable when scripts or users connect directly to the database. HotelGuard centralizes business rules, weekday/holiday DML restrictions, immutable audit logging, and bind-variable/input-validated queries inside Oracle PL/SQL, paired with a live interactive console for Phase VII.

---

## Objectives

* **Main Objective:** Design, implement, secure, and demonstrate a normalized Oracle 21c database solution (`d_27104_igor_hotelguard_db`, schema `igor_admin`) that enforces operational policies and records auditable events for hotel stay and security operations.
* **Specific Objectives:**
  * Normalize hotel booking and operations data into Third Normal Form (3NF) with supporting entity-relationship diagrams (ERD) and data dictionary documentation.
  * Provision and verify the `d_27104_igor_hotelguard_db` PDB, core tables, seed data, and reporting views.
  * Build reusable PL/SQL functions, procedures, a test date-context package, cursor/window-function analytics, and a compound trigger with autonomous audit logging.
  * Enforce least privilege, SQL injection defense, and `TKPROF` performance tracing.
  * Deliver a live PDB-connected innovation, an 8-stage data pipeline, a 10-slide presentation (`GroupD_27104_Igor_HotelGuard_presentation.pptx`), and complete GitHub documentation.

---

## Repository Structure

```text
Igor_27104_hotel-guard-/
├── README.md
├── data/
│   ├── dataset_card.md
│   └── raw/
│       └── hotel_bookings.csv
├── database/
│   └── setup/
│       ├── 01_create_pdb.sql
│       ├── 02_create_tables.sql
│       ├── 03_seed_data.sql
│       ├── 04_create_views.sql
│       └── 05_verify.sql
├── docs/
│   ├── business_process/
│   │   └── business_process_diagram.pdf
│   ├── design/
│   │   ├── data_dictionary.md
│   │   ├── erd.png
│   │   └── normalization.md
│   ├── pipeline/
│   │   └── data_pipeline.png
│   ├── presentation/
│   │   └── GroupD_27104_Igor_HotelGuard_presentation.pptx
│   ├── proposal/
│   │   └── proposal.md
│   ├── research/
│   │   └── research_log.md
│   └── phase6_report.pdf
├── innovation/
│   ├── README.md
│   ├── app.py
│   └── requirements.txt
├── plsql/
│   ├── analytics/
│   │   └── hg_occupancy_analytics.sql
│   ├── functions/
│   │   ├── fn_hg_active_stay_count.sql
│   │   └── fn_hg_check_dml_restricted.sql
│   ├── packages/
│   │   └── pkg_hg_test_ctx.sql
│   ├── procedures/
│   │   ├── sp_hg_search_room_secure.sql
│   │   └── sp_hg_write_audit.sql
│   └── triggers/
│       └── trg_hg_stays_compound.sql
├── queries/
│   ├── audit_log_queries.sql
│   └── hotel_operations_queries.sql
├── screenshots/
├── tests/
│   ├── test_security_and_sql_injection.sql
│   └── test_triggers_and_audit.sql
└── trace/
    ├── tkprof_tx1_lookup.txt
    └── tkprof_tx2_join.txt
