from db import get_connection

def fetch_all():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT empno, ename, job, sal FROM emp ORDER BY empno")
    rows = cur.fetchall()
    conn.close()
    return rows

def insert_emp(empno, ename, job, sal):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO emp (empno, ename, job, sal) VALUES (:1, :2, :3, :4)",
        (empno, ename, job, sal)
    )
    conn.commit()
    conn.close()

def update_emp(empno, ename, job, sal):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE emp SET ename=:1, job=:2, sal=:3 WHERE empno=:4",
        (ename, job, sal, empno)
    )
    conn.commit()
    conn.close()

def delete_emp(empno):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM emp WHERE empno=:1", (empno,))
    conn.commit()
    conn.close()
