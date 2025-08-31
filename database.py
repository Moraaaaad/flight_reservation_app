import sqlite3

DB_NAME = "flights.db"

def _conn():
    return sqlite3.connect(DB_NAME)

def create_table():
    with _conn() as conn:
        c = conn.cursor()
        c.execute(
            """CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                flight_number TEXT NOT NULL,
                departure TEXT NOT NULL,
                destination TEXT NOT NULL,
                date TEXT NOT NULL,
                seat_number TEXT NOT NULL
            )"""
        )
        conn.commit()

def create_reservation(name, flight_number, departure, destination, date, seat_number):
    with _conn() as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?, ?, ?, ?, ?, ?)",
            (name, flight_number, departure, destination, date, seat_number),
        )
        conn.commit()

def get_all_reservations():
    with _conn() as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM reservations ORDER BY id DESC")
        return c.fetchall()

def get_reservation_by_id(res_id: int):
    with _conn() as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM reservations WHERE id=?", (res_id,))
        return c.fetchone()

def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    with _conn() as conn:
        c = conn.cursor()
        c.execute(
            """UPDATE reservations
               SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
               WHERE id=?""",
            (name, flight_number, departure, destination, date, seat_number, res_id),
        )
        conn.commit()

def delete_reservation(res_id):
    with _conn() as conn:
        c = conn.cursor()
        c.execute("DELETE FROM reservations WHERE id=?", (res_id,))
        conn.commit()
