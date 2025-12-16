from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_PATH = r"C:\Users\UT\Desktop\backend_project\OOPS\Database\student.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        branch TEXT,
        year INTEGER,
        marks REAL
    )
    """)
    conn.commit()
    conn.close()

create_table()

@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return jsonify([dict(row) for row in students])

@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, branch, year, marks) VALUES (?, ?, ?, ?)",
        (data["name"], data["branch"], data["year"], data["marks"])
    )
    conn.commit()
    conn.close()
    return {"message": "Student added"}

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.json

    conn = get_db_connection()
    result = conn.execute(
        "UPDATE students SET marks = ? WHERE id = ?",
        (data["marks"], student_id)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return {"error": "Student not found"}, 404

    return {"message": "Marks updated"}

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db_connection()
    result = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return {"error": "Student not found"}, 404

    return {"message": "Student deleted"}

if __name__ == "__main__":
    app.run(debug=True)
