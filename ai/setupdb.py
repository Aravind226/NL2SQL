import sqlite3

conn = sqlite3.connect("college.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    cgpa REAL,
    department TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Courses (
    id INTEGER PRIMARY KEY,
    course_name TEXT,
    credits INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Enrollments (
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY(student_id) REFERENCES Students(id),
    FOREIGN KEY(course_id) REFERENCES Courses(id)
)
""")

cursor.execute("DELETE FROM Students")
cursor.execute("DELETE FROM Courses")
cursor.execute("DELETE FROM Enrollments")

students = [
    (1, "Alice", 9.1, "CSE"),
    (2, "Bob", 7.8, "ISE"),
    (3, "Charlie", 8.5, "CSE"),
    (4, "David", 9.4, "ECE"),
    (5, "Eva", 8.9, "CSE")
]

courses = [
    (1, "DBMS", 4),
    (2, "Operating Systems", 4),
    (3, "Machine Learning", 3)
]

enrollments = [
    (1, 1),
    (1, 2),

    (2, 1),

    (3, 3),

    (4, 2),

    (5, 1),
    (5, 3)
]

cursor.executemany(
    "INSERT INTO Students VALUES (?, ?, ?, ?)",
    students
)

cursor.executemany(
    "INSERT INTO Courses VALUES (?, ?, ?)",
    courses
)

cursor.executemany(
    "INSERT INTO Enrollments VALUES (?, ?)",
    enrollments
)

conn.commit()
conn.close()

print("Database created")