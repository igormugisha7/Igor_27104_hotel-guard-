-- ============================================================================
-- Student Name : Mugisha Igor
-- Student ID   : 27104
-- Group        : Group D
-- Project      : HotelGuard
-- Phase        : III/VI - Schema & Object Verification
-- ============================================================================

SELECT SYS_CONTEXT('USERENV', 'CON_NAME') AS current_pdb,
       USER AS current_schema
FROM dual;

SELECT table_name
FROM user_tables
ORDER BY table_name;

SELECT object_name, object_type, status
FROM user_objects
WHERE object_type IN ('PROCEDURE', 'FUNCTION', 'PACKAGE', 'PACKAGE BODY', 'TRIGGER', 'VIEW')
ORDER BY object_type, object_name;
