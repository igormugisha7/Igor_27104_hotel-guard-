-- ============================================================================
-- Student Name : Mugisha Igor
-- Student ID   : 27104
-- Group        : Group D
-- Project      : HotelGuard
-- Phase        : III - PDB and Admin Schema Setup
-- ============================================================================

-- Run as SYS in CDB$ROOT (XE)
ALTER SESSION SET CONTAINER = CDB$ROOT;

CREATE PLUGGABLE DATABASE d_27104_igor_hotelguard_db
  ADMIN USER igor_admin IDENTIFIED BY "<your_password>"
  FILE_NAME_CONVERT = ('C:\app\Diane\product\21c\oradata\XE\pdbseed\',
                       'C:\app\Diane\product\21c\oradata\XE\d_27104_igor_hotelguard_db\');

ALTER PLUGGABLE DATABASE d_27104_igor_hotelguard_db OPEN READ WRITE;
ALTER PLUGGABLE DATABASE d_27104_igor_hotelguard_db SAVE STATE;

ALTER SESSION SET CONTAINER = d_27104_igor_hotelguard_db;

GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW, CREATE SEQUENCE,
      CREATE PROCEDURE, CREATE TRIGGER, UNLIMITED TABLESPACE
TO igor_admin;
