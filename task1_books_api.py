
import requests
import sqlite3

API_URL = "https://openlibrary.org/subjects/science.json?limit=10"
DB_NAME = "books.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()
    return conn


def fetch_books():
    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()

        data = response.json()
        return data.get("works", [])

    except requests.RequestException as error:
        print("API request failed:", error)
        return []


def save_books(conn, books):
    cursor = conn.cursor()

    for book in books:
        title = book.get("title", "Unknown")
        authors = book.get("authors", [])
        author = ", ".join(
            item.get("name", "Unknown") for item in authors
        ) or "Unknown"

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    conn.commit()


def display_books(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, author, publication_year
        FROM books
    """)

    records = cursor.fetchall()

    print("\nBooks stored in SQLite:\n")

    for record in records:
        print(record)


def main():
    conn = create_database()

    try:
        books = fetch_books()

        if books:
            save_books(conn, books)
            print(f"Successfully fetched {len(books)} books.")
        else:
            print("No books were retrieved.")

        display_books(conn)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
