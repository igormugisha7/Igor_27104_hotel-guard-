# Student: Mugisha Igor | ID: 27104 | Group D | Project: HotelGuard
import os
import oracledb
import streamlit as st

st.set_page_config(page_title="HotelGuard Live PDB Innovation", layout="wide")
st.title("HotelGuard — Live Oracle PDB Operations & Audit Console")
st.caption("PDB: d_27104_igor_hotelguard_db | Schema: igor_admin | Mugisha Igor (27104, Group D)")

with st.sidebar:
    st.header("PDB Connection")
    host = st.text_input("Host", value=os.getenv("HG_DB_HOST", "localhost"))
    port = st.text_input("Port", value=os.getenv("HG_DB_PORT", "1521"))
    service_name = st.text_input("PDB Service Name", value=os.getenv("HG_DB_SERVICE", "d_27104_igor_hotelguard_db"))
    username = st.text_input("Schema User", value=os.getenv("HG_DB_USER", "igor_admin"))
    password = st.text_input("Password (<your_password>)", type="password", value=os.getenv("HG_DB_PASSWORD", ""))

def get_connection():
    if not password:
        raise ValueError("Enter your PDB password in the sidebar (never commit real passwords).")
    dsn = f"{host}:{port}/{service_name}"
    return oracledb.connect(user=username, password=password, dsn=dsn)

def run_query(sql, params=None):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params or {})
            cols = [d[0] for d in cur.description] if cur.description else []
            rows = cur.fetchall() if cur.description else []
            return cols, rows

if st.button("Check Live PDB & Active Stays"):
    try:
        _, pdb_rows = run_query(
            "SELECT SYS_CONTEXT('USERENV', 'CON_NAME'), USER, fn_hg_active_stay_count() FROM dual"
        )
        pdb_name, cur_user, active_cnt = pdb_rows[0]
        c1, c2, c3 = st.columns(3)
        c1.metric("Connected PDB", pdb_name)
        c2.metric("Active Schema", cur_user)
        c3.metric("Active Stays (PL/SQL)", active_cnt)
    except Exception as exc:
        st.error(f"Connection or query error: {exc}")

tab1, tab2, tab3 = st.tabs(["Occupancy & Audit Log", "Secure Room Lookup", "Test Trigger Rule"])

with tab1:
    if st.button("Refresh Occupancy & Audit Log"):
        try:
            o_cols, o_rows = run_query("SELECT * FROM v_hg_room_occupancy ORDER BY room_number")
            st.subheader("Room Occupancy (v_hg_room_occupancy)")
            st.dataframe([dict(zip(o_cols, r)) for r in o_rows], use_container_width=True)

            a_cols, a_rows = run_query(
                "SELECT audit_id, db_user, action_date, table_name, dml_type, status, reason "
                "FROM hg_audit_log ORDER BY audit_id DESC FETCH FIRST 15 ROWS ONLY"
            )
            st.subheader("Recent Audit Events (hg_audit_log)")
            st.dataframe([dict(zip(a_cols, r)) for r in a_rows], use_container_width=True)
        except Exception as exc:
            st.error(str(exc))

with tab2:
    room_input = st.text_input("Room Number (validated via SP_HG_SEARCH_ROOM_SECURE)", value="101")
    if st.button("Run Secure Room Search"):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    out_cur = cur.var(oracledb.CURSOR)
                    cur.callproc("sp_hg_search_room_secure", [room_input, out_cur])
                    res_cur = out_cur.getvalue()
                    cols = [d[0] for d in res_cur.description]
                    rows = res_cur.fetchall()
                    st.dataframe([dict(zip(cols, r)) for r in rows], use_container_width=True)
        except Exception as exc:
            st.warning(f"Blocked or failed as expected: {exc}")

with tab3:
    sim_date = st.text_input("Simulated Action Date (YYYY-MM-DD, e.g. 2026-12-14 is Monday)", value="2026-12-14")
    if st.button("Attempt Stay Insert (Enforced by TRG_HG_STAYS_COMPOUND)"):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.callproc("pkg_hg_test_ctx.set_test_date", [
                        cur.var(oracledb.DB_TYPE_DATE).setvalue(0, __import__("datetime").date.fromisoformat(sim_date))
                    ])
                    cur.execute(
                        "INSERT INTO hg_stays (room_id, guest_id, check_in_date, stay_status) "
                        "SELECT r.room_id, g.guest_id, TO_DATE(:d, 'YYYY-MM-DD'), 'ACTIVE' "
                        "FROM hg_rooms r, hg_guests g "
                        "WHERE r.room_number = '101' AND g.id_number = 'NID-RW-1002'",
                        {"d": sim_date},
                    )
                    cur.callproc("pkg_hg_test_ctx.clear_test_date")
                    conn.commit()
                    st.success("Insert allowed and committed.")
        except Exception as exc:
            try:
                with get_connection() as conn2:
                    with conn2.cursor() as cur2:
                        cur2.callproc("pkg_hg_test_ctx.clear_test_date")
            except Exception:
                pass
            st.error(f"Database trigger denied action: {exc}")
