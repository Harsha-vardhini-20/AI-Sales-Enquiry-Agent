
import sqlite3

def create_database():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            phone TEXT,
            enquiry TEXT NOT NULL,
            ai_summary TEXT DEFAULT '',
            suggested_reply TEXT DEFAULT '',
            category TEXT DEFAULT '',
            priority TEXT DEFAULT ''
        )
    """)

    cursor.execute("PRAGMA table_info(enquiries)")
    columns = [column[1] for column in cursor.fetchall()]

    if "ai_summary" not in columns:
        cursor.execute("ALTER TABLE enquiries ADD COLUMN ai_summary TEXT DEFAULT ''")

    if "suggested_reply" not in columns:
        cursor.execute("ALTER TABLE enquiries ADD COLUMN suggested_reply TEXT DEFAULT ''")

    if "category" not in columns:
        cursor.execute("ALTER TABLE enquiries ADD COLUMN category TEXT DEFAULT ''")

    if "priority" not in columns:
        cursor.execute("ALTER TABLE enquiries ADD COLUMN priority TEXT DEFAULT ''")

    conn.commit()
    conn.close()


def save_enquiry(customer_name, phone, enquiry,
                 ai_summary="", suggested_reply="",
                 category="", priority=""):

    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO enquiries
        (customer_name, phone, enquiry, ai_summary,
         suggested_reply, category, priority)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        customer_name,
        phone,
        enquiry,
        ai_summary,
        suggested_reply,
        category,
        priority
    ))

    conn.commit()
    conn.close()


def get_enquiries():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, customer_name, phone, enquiry,
               ai_summary, suggested_reply, category, priority
        FROM enquiries
    """)

    data = cursor.fetchall()
    conn.close()

    return data
