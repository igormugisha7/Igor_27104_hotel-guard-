# HotelGuard — Hotel Operations, Stay Tracking & Rule-Enforced Database System

## Identity
* **Project Title:** HotelGuard
* **Student Name:** Mugisha Igor
* **Student ID:** 27104
* **Group:** Group D
* **Course:** INSY 8311 – Database Development with PL/SQL (AUCA, Semester I, 2026–2027)
* **Instructor:** Eric Maniraguha
* **Pluggable Database (PDB):** `d_27104_igor_hotelguard_db` (Schema: `igor_admin`)

## Problem and Objectives
* **Problem Statement:** Hotel operations—room availability, guest stays, and security logs—require strict business rule enforcement, reliable audit trails when unauthorized changes occur, and safe multi-user data access without relying solely on client-side application checks.
* **Main Objective:** Design and implement a normalized Oracle 21c relational database and PL/SQL layer for HotelGuard that enforces operational rules, records audit events, supports analytics, and exposes live interactive functionality through a connected tool.
* **Specific Objectives:**
  1. Model and normalize hotel rooms, guests, stays, security logs, and holiday rules into 3NF (`docs/design/`).
  2. Build PL/SQL procedures, functions, packages, analytic queries, and simple/compound triggers (`plsql/`).
  3. Enforce weekday and upcoming-month holiday DML restrictions with autonomous audit logging (`HG_AUDIT_LOG`), least-privilege access control, and bind-variable SQL injection prevention.
  4. Connect a live interactive innovation (`innovation/`) and present the end-to-end data pipeline (`docs/pipeline/data_pipeline.png`).

## Data Source
* **Dataset:** HotelGuard hospitality operations & stay/security dataset (see `data/raw/`).
* **Source Link:** `<dataset_source_link>`
* **Licence:** `<dataset_licence>`
* **Dataset Size:** `<dataset_size_and_row_counts>`
* **Dataset Card:** [data/dataset_card.md](data/dataset_card.md)

## Business Process
* **Modeling Tool:** `<modeling_tool_used_e.g._draw.io_or_Lucidchart>`
* **Published Diagram Link:** `<published_business_process_diagram_link>` (see also `docs/business_process/`)

## Database Design
* **ERD Image:** ![HotelGuard ERD](docs/design/erd.png)
* **Normalization & Data Dictionary:** [docs/design/normalization.md](docs/design/normalization.md) and [docs/design/data_dictionary.md](docs/design/data_dictionary.md)

## How to Run
Run scripts sequentially using `<your_password>` (never commit real passwords):

1. **Create and open PDB (`SYS` on `XE`):** Run `database/setup/01_create_pdb.sql` to create `d_27104_igor_hotelguard_db` and schema `igor_admin`.
2. **Create tables & seed data:** Run `database/setup/02_create_tables.sql`, `database/setup/03_seed_data.sql`, `database/setup/04_create_views.sql`, and `database/setup/05_verify.sql`.
3. **Compile PL/SQL objects & triggers:** Run scripts under `plsql/functions/`, `plsql/procedures/`, `plsql/packages/`, `plsql/analytics/`, and `plsql/triggers/`.
4. **Run queries & tests:** Execute audit/reporting queries in `queries/` and test scripts in `tests/`.
5. **Run innovation:** Follow setup instructions in [innovation/README.md](innovation/README.md).

## PL/SQL, Triggers and Security
* **Procedures, Functions & Package:** Modular PL/SQL logic in `plsql/` handling hotel operations, stay counts, holiday/date checks (`fn_hg_check_dml_restricted`), autonomous audit writes (`sp_hg_write_audit`), test date context (`pkg_hg_test_ctx`), and parameterized room lookup (`sp_hg_search_room_secure`).
* **Triggers & Auditing:** Simple row-level guards on rooms and guests plus a compound trigger on stays (`trg_hg_stays_compound`) enforce weekend-only / non-holiday DML rules and log `ALLOWED` or `DENIED` actions into `HG_AUDIT_LOG` using `PRAGMA AUTONOMOUS_TRANSACTION`.
* **Access Control & SQL Injection:** Restricted accounts (such as `hg_clerk`) are granted minimal privileges (`CREATE SESSION`, `SELECT` on permitted views, `QUOTA 0`) and blocked from unauthorized writes, while dynamic queries use input validation and bind variables (`:b_room_num`).

## Innovation
* **What It Does:** `<brief_description_of_live_interactive_tool_connected_to_pdb>`
* **Tool Used:** `<tool_name_and_version>`
* **Documentation & Screenshots:** [innovation/README.md](innovation/README.md)

## Data Pipeline, Challenges and Future Work
* **Pipeline Diagram:** ![HotelGuard Data Pipeline](docs/pipeline/data_pipeline.png)
* **Pipeline Summary (Stages 1–8):** Raw data (`data/raw/`) is profiled and modeled into 3NF (`docs/design/`), hosted in `d_27104_igor_hotelguard_db`, cleaned and loaded into tables, processed via PL/SQL business logic and analytics, governed by DML triggers, least-privilege security, and `HG_AUDIT_LOG`, surfaced through the innovation layer, and presented as operational results.
* **Challenges:** Resolving Windows `TKPROF` trace paths, preventing mutating-table errors via a compound trigger, preserving denied audit rows across rollbacks via autonomous transactions, and resetting simulated test dates cleanly.
* **Future Work:** Automate holiday schedule updates, add fine-grained auditing on sensitive guest fields, expand role-based API wrappers, and add automated regression checks.

## References (APA)
* `<Author_or_Organization>. (<Year>). <Title of dataset, documentation, or tool>. <Publisher_or_URL>`
