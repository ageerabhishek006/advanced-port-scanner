
import sqlite3
import hashlib
import os
import sys


def get_database_path():

    if getattr(sys, "frozen", False):
        # Running as EXE
        base_path = os.path.join(
            os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
            "AdvancedPortScanner"
        )
    else:
        # Running from Python source
        base_path = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

    os.makedirs(base_path, exist_ok=True)

    return os.path.join(
        base_path,
        "scanner.db"
    )


DATABASE_NAME = get_database_path()


class Database:

    def __init__(self):
        self.connection = sqlite3.connect(
            DATABASE_NAME,
            check_same_thread=False
        )

        self.create_tables()

    # ==========================================
    # CREATE DATABASE TABLES
    # ==========================================

    def create_tables(self):

        cursor = self.connection.cursor()

        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                emp_id TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        # Scan history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS scan_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                target TEXT NOT NULL,
                start_port INTEGER NOT NULL,
                end_port INTEGER NOT NULL,
                open_ports INTEGER DEFAULT 0,
                scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        self.connection.commit()

    # ==========================================
    # PASSWORD HASHING
    # ==========================================

    def hash_password(self, password):

        return hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()

    # ==========================================
    # REGISTER USER
    # ==========================================

    def register_user(
        self,
        name,
        emp_id,
        email,
        password
    ):

        try:

            hashed_password = self.hash_password(
                password
            )

            cursor = self.connection.cursor()

            cursor.execute("""
                INSERT INTO users
                (
                    name,
                    emp_id,
                    email,
                    password
                )
                VALUES (?, ?, ?, ?)
            """, (
                name,
                emp_id,
                email,
                hashed_password
            ))

            self.connection.commit()

            return True, "Registration successful."

        except sqlite3.IntegrityError:

            return False, (
                "Employee ID or email already exists."
            )

        except sqlite3.Error as error:

            return False, str(error)

    # ==========================================
    # LOGIN USER
    # ==========================================

    def login_user(
        self,
        emp_id,
        password
    ):

        hashed_password = self.hash_password(
            password
        )

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                emp_id,
                email
            FROM users
            WHERE emp_id = ?
            AND password = ?
        """, (
            emp_id,
            hashed_password
        ))

        user = cursor.fetchone()

        if user:

            return True, user

        return False, None

    # ==========================================
    # SAVE SCAN HISTORY
    # ==========================================

    def save_scan(
        self,
        user_id,
        target,
        start_port,
        end_port,
        open_ports
    ):

        try:

            cursor = self.connection.cursor()

            cursor.execute("""
                INSERT INTO scan_history
                (
                    user_id,
                    target,
                    start_port,
                    end_port,
                    open_ports
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                user_id,
                target,
                start_port,
                end_port,
                open_ports
            ))

            self.connection.commit()

            return True

        except sqlite3.Error as error:

            print(
                "Database error:",
                error
            )

            return False

    # ==========================================
    # GET SCAN HISTORY
    # ==========================================

    def get_scan_history(self, user_id):

        try:

            cursor = self.connection.cursor()

            cursor.execute("""
                SELECT
                    id,
                    target,
                    start_port,
                    end_port,
                    open_ports,
                    scan_time
                FROM scan_history
                WHERE user_id = ?
                ORDER BY scan_time DESC
            """, (
                user_id,
            ))

            return cursor.fetchall()

        except sqlite3.Error as error:

            print(
                "Database error:",
                error
            )

            return []

    # ==========================================
    # CLOSE DATABASE
    # ==========================================

    def close(self):

        self.connection.close()


# ==============================================
# TEST DATABASE
# ==============================================

if __name__ == "__main__":

    db = Database()

    # Test registration
    success, message = db.register_user(
        "Test User",
        "EMP001",
        "test@example.com",
        "test123"
    )

    print(message)

    # Test login
    success, user = db.login_user(
        "EMP001",
        "test123"
    )

    if success:

        print("Login successful!")
        print("User:", user)

        # Test saving a scan
        saved = db.save_scan(
            user_id=user[0],
            target="127.0.0.1",
            start_port=1,
            end_port=1024,
            open_ports=2
        )

        if saved:
            print("Scan history saved!")

        # Test retrieving scan history
        history = db.get_scan_history(
            user_id=user[0]
        )

        print("\nScan History:")

        for scan in history:
            print(scan)

    else:

        print("Login failed.")

    db.close()

