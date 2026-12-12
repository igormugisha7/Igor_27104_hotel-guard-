# HotelGuard Live Innovation — Interactive PDB Console

* **Student:** Mugisha Igor (ID: 27104) | **Group:** Group D | **PDB:** `d_27104_igor_hotelguard_db` (Schema: `igor_admin`)[cite: 1, 2]

## What It Does
Connects directly to the live Oracle 21c XE pluggable database `d_27104_igor_hotelguard_db` to inspect room occupancy (`v_hg_room_occupancy`) and audit history (`hg_audit_log`), invoke PL/SQL (`fn_hg_active_stay_count` and `sp_hg_search_room_secure`), and test weekday/holiday stay insertion against `trg_hg_stays_compound`[cite: 2, 3, 4].

## Tool & Versions
* **UI Framework:** Python + Streamlit (`streamlit>=1.35.0`)
* **Database Driver:** `python-oracledb` (`oracledb>=2.2.0`) connecting to Oracle Database 21c Express Edition PDB `d_27104_igor_hotelguard_db`[cite: 2, 3]

## How to Connect & Run
1. Install dependencies from `innovation/`:
   ```bash
   pip install -r requirements.txt
