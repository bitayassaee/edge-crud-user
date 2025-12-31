from app.db import get_connection

def create_user(name: str, family: str, birth_date: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (name, family, birth_date) VALUES (?, ?, ?)",
        (name, family, birth_date)
    )

    conn.commit()
    conn.close()

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, family, birth_date FROM users")
    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "id": row[0],
            "name": row[1],
            "family": row[2],
            "birth_date": row[3]
        }
        for row in rows
    ]

def delete_user(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
