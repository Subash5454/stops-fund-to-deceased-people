import sqlite3

# Connect or create the database
conn = sqlite3.connect("fund_systems.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Aadhar_Details (
    Aadhar_Number TEXT PRIMARY KEY,
    Name TEXT,
    DOB TEXT,
    Address TEXT,
    Status TEXT
)
""")

# Insert data
records = [
    ("657432189012", "Ravi Kumar", "1985-03-12", "12, MG Road, Chennai, Tamil Nadu", "Active"),
    ("721098654321", "Priya Sharma", "1992-08-25", "45, Lake View Street, Coimbatore", "Active"),
    ("934567812345", "Suresh Reddy", "1979-01-05", "67, Gandhi Nagar, Hyderabad", "Active"),
    ("845612309876", "Meena Devi", "1988-09-14", "9, Nethaji Street, Madurai", "Active"),
    ("709834561230", "Arjun Singh", "1995-11-02", "32, College Road, Bengaluru", "Inactive"),
    ("823456789012", "Kavitha Raj", "1990-06-19", "8, Kamaraj Nagar, Salem", "Active"),
    ("612398745601", "Mohan Das", "1969-04-23", "25, North Street, Tiruchirappalli", "Inactive"),
    ("734589012376", "Lakshmi Narayanan", "1983-12-07", "56, Anna Salai, Chennai", "Active"),
    ("890123654789", "Deepa Nair", "1997-10-18", "44, MG Layout, Kochi, Kerala", "Active"),
    ("998877665544", "Karthik Srinivas", "1981-02-11", "21, High Road, Thanjavur", "Inactive")
]

cursor.executemany("INSERT OR IGNORE INTO Aadhar_Details VALUES (?, ?, ?, ?, ?)", records)

# Save changes and close
conn.commit()
conn.close()

print("Database and table created successfully!")
