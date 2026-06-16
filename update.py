import sqlite3

# Create/Open Database
conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# Drop the table if it already exists to ensure the script is repeatable
cursor.execute("DROP TABLE IF EXISTS staff")

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS staff (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary REAL
)
""")

# Insert Records 
staff_data = [
    (1, 'Ali', 40000.0),
    (2, 'Maryam', 10000.0),
    (3, 'John', 30000.0)
]
cursor.executemany("INSERT INTO staff VALUES (?, ?, ?)", staff_data)
conn.commit()

print(" All Staff Records ")
cursor.execute("SELECT * FROM staff")
for staff in cursor.fetchall():
    print(staff)

# Update Salary
cursor.execute("""
UPDATE staff
SET salary = ?
WHERE id = ?
""", (80000.0, 2))
conn.commit()

print("\n=== After Salary Update ===")
cursor.execute("SELECT * FROM staff")
for staff in cursor.fetchall():
    print(staff)

# Delete Record
cursor.execute("""
DELETE FROM staff
WHERE id = ?
""", (3,))
conn.commit()

print("\n=== After Deleting One Record ===")
cursor.execute("SELECT * FROM staff")
for staff in cursor.fetchall():
    print(staff)

# Close Database
conn.close()