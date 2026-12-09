
import csv
import sqlite3
import os

CSV_FILE = "users.csv"
DB_FILE = "users.db"


def create_database():
    conn = sqlite3.connect(DB_FILE)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()

    return conn


def import_users(conn):
    if not os.path.exists(CSV_FILE):
        print("CSV file not found.")
        return

    cursor = conn.cursor()

    inserted = 0
    skipped = 0

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not {"name", "email"}.issubset(
            set(reader.fieldnames)
        ):
            raise ValueError("CSV must contain name and email columns.")

        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()

            if not name or not email or "@" not in email:
                skipped += 1
                continue

            try:
                cursor.execute("""
                    INSERT INTO users (name, email)
                    VALUES (?, ?)
                """, (name, email))

                inserted += 1

            except sqlite3.IntegrityError:
                skipped += 1

    conn.commit()

    print(f"Successfully inserted: {inserted}")
    print(f"Skipped records: {skipped}")


def display_users(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    records = cursor.fetchall()

    print("\nUsers stored in database:\n")

    for record in records:
        print(record)


def main():
    conn = create_database()

    try:
        import_users(conn)
        display_users(conn)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
