import sqlite3

def create_db():

    conn = sqlite3.connect("omniarena.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS run_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dataset TEXT,
        anomalies INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def insert_log(dataset, anomalies):

    conn = sqlite3.connect("omniarena.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO run_logs(
            dataset,
            anomalies
        )
        VALUES (?,?)
        """,
        (dataset, anomalies)
    )

    conn.commit()
    conn.close()