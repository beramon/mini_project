"""MySQL connection and CRUD functions for the Students table."""
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Open a connection to the MySQL database using settings from .env."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "student_management"),
    )


# ---------- CREATE ----------
def add_student(full_name, email, major, year_level):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO Students (full_name, email, major, year_level) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (full_name, email, major, year_level))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


# ---------- READ ----------
def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT student_id, full_name, email, major, year_level FROM Students ORDER BY student_id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def search_students(keyword):
    conn = get_connection()
    cursor = conn.cursor()
    like = f"%{keyword}%"
    sql = """SELECT student_id, full_name, email, major, year_level FROM Students
             WHERE full_name LIKE %s OR email LIKE %s OR major LIKE %s
             ORDER BY student_id"""
    cursor.execute(sql, (like, like, like))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


# ---------- UPDATE ----------
def update_student(student_id, full_name, email, major, year_level):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """UPDATE Students
             SET full_name = %s, email = %s, major = %s, year_level = %s
             WHERE student_id = %s"""
    cursor.execute(sql, (full_name, email, major, year_level, student_id))
    conn.commit()
    count = cursor.rowcount
    cursor.close()
    conn.close()
    return count


# ---------- DELETE ----------
def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Students WHERE student_id = %s", (student_id,))
    conn.commit()
    count = cursor.rowcount
    cursor.close()
    conn.close()
    return count
