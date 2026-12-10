import sqlite3

DB_NAME = "hospital.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS doctors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                specialization TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                phone TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                doctor_id INTEGER NOT NULL,
                date_time TEXT NOT NULL,
                reason TEXT,
                FOREIGN KEY (patient_id) REFERENCES patients(id),
                FOREIGN KEY (doctor_id) REFERENCES doctors(id)
            )
        """)
        conn.commit()


def add_doctor():
    name = input("Doctor name: ").strip()
    spec = input("Specialization: ").strip()
    if not name or not spec:
        print("Name and specialization are required.")
        return
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO doctors (name, specialization) VALUES (?, ?)",
            (name, spec),
        )
        conn.commit()
    print("Doctor added.")


def view_doctors():
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name, specialization FROM doctors").fetchall()
    if not rows:
        print("No doctors found.")
        return
    print("\n--- Doctors ---")
    for r in rows:
        print(f"[{r[0]}] {r[1]} ({r[2]})")


def add_patient():
    name = input("Patient name: ").strip()
    try:
        age = int(input("Age: ").strip())
    except ValueError:
        print("Age must be a number.")
        return
    gender = input("Gender (M/F/Other): ").strip()
    phone = input("Phone: ").strip()
    if not name or age < 0:
        print("Valid name and age are required.")
        return
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO patients (name, age, gender, phone) VALUES (?, ?, ?, ?)",
            (name, age, gender, phone),
        )
        conn.commit()
    print("Patient registered.")


def view_patients():
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name, age, gender, phone FROM patients").fetchall()
    if not rows:
        print("No patients found.")
        return
    print("\n--- Patients ---")
    for r in rows:
        print(f"[{r[0]}] {r[1]} | Age: {r[2]} | Gender: {r[3]} | Phone: {r[4]}")


def book_appointment():
    view_patients()
    view_doctors()
    try:
        patient_id = int(input("Enter Patient ID: ").strip())
        doctor_id = int(input("Enter Doctor ID: ").strip())
    except ValueError:
        print("IDs must be numbers.")
        return
    date_time = input("Date & Time (e.g., 2026-12-15 10:30): ").strip()
    reason = input("Reason for visit: ").strip()

    with get_connection() as conn:
        p_exists = conn.execute("SELECT 1 FROM patients WHERE id = ?", (patient_id,)).fetchone()
        d_exists = conn.execute("SELECT 1 FROM doctors WHERE id = ?", (doctor_id,)).fetchone()
        if not p_exists or not d_exists:
            print("Invalid Patient ID or Doctor ID.")
            return
        conn.execute(
            """
            INSERT INTO appointments (patient_id, doctor_id, date_time, reason)
            VALUES (?, ?, ?, ?)
            """,
            (patient_id, doctor_id, date_time, reason),
        )
        conn.commit()
    print("Appointment booked.")


def view_appointments():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT a.id, p.name, d.name, d.specialization, a.date_time, a.reason
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            JOIN doctors d ON a.doctor_id = d.id
            ORDER BY a.date_time
        """).fetchall()
    if not rows:
        print("No appointments scheduled.")
        return
    print("\n--- Appointments ---")
    for r in rows:
        print(f"[{r[0]}] {r[4]} | Patient: {r[1]} | Dr. {r[2]} ({r[3]}) | Reason: {r[5]}")


def main():
    init_db()
    menu = {
        "1": ("Add Doctor", add_doctor),
        "2": ("View Doctors", view_doctors),
        "3": ("Add Patient", add_patient),
        "4": ("View Patients", view_patients),
        "5": ("Book Appointment", book_appointment),
        "6": ("View Appointments", view_appointments),
    }
    while True:
        print("\n=== Hospital Management System ===")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("7. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "7":
            print("Goodbye!")
            break
        action = menu.get(choice)
        if action:
            action[1]()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
