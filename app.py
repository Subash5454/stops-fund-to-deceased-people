from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create Death_Details table in death.db if not exists
def create_death_table():
    conn = sqlite3.connect("death.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Death_Details (
        aadhar TEXT PRIMARY KEY,
        name TEXT,
        date_of_death TEXT,
        cause TEXT
    )
    """)

    conn.commit()
    conn.close()

create_death_table()  # Create table at startup

# Home page
@app.route('/')
def home():
    return render_template('death_registration.html')

# Register death
@app.route('/register_death', methods=['POST'])
def register_death():
    aadhar = request.form['aadhar']
    name = request.form['name']
    date_of_death = request.form['date_of_death']
    cause = request.form['cause']

    # Step 1: Check in death.db if Aadhaar already registered
    conn_death = sqlite3.connect("death.db")
    cursor_death = conn_death.cursor()
    cursor_death.execute("SELECT * FROM Death_Details WHERE aadhar=?", (aadhar,))
    death_record = cursor_death.fetchone()

    if death_record:
        message = "This Aadhaar is already marked as Inactive."
        conn_death.close()
    else:
        # Step 2: Check if Aadhaar exists in Aadhaar database
        conn_aadhar = sqlite3.connect("fund_systems.db")
        cursor_aadhar = conn_aadhar.cursor()
        cursor_aadhar.execute("SELECT * FROM Aadhar_Details WHERE Aadhar_Number=?", (aadhar,))
        aadhar_record = cursor_aadhar.fetchone()

        if aadhar_record:
            # Step 3: Mark Aadhaar as Inactive
            cursor_aadhar.execute("UPDATE Aadhar_Details SET Status='Inactive' WHERE Aadhar_Number=?", (aadhar,))
            conn_aadhar.commit()
            conn_aadhar.close()

            # Step 4: Insert into Death_Details database
            cursor_death.execute(
                "INSERT INTO Death_Details VALUES (?, ?, ?, ?)",
                (aadhar, name, date_of_death, cause)
            )
            conn_death.commit()
            message = f"Death of {name} registered successfully. Aadhaar marked as Inactive."
            conn_death.close()
        else:
            message = "Aadhaar number not found in database."
            conn_aadhar.close()
            conn_death.close()

    return render_template('death_registration.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)
