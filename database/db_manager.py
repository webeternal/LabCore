import psycopg2


def connect_db(
    dbname="lab_db", user="IASBS", password="iasbs1234", host="localhost", port=5432
):
    return psycopg2.connect(
        f"dbname={dbname} user={user} password={password} host={host} port={port}"
    )


def init_db():
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS devices (
                    id TEXT PRIMARY KEY,
                    name TEXT,
                    status TEXT,
                    location TEXT,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS records (
                    id TEXT PRIMARY KEY,
                    device_id TEXT,
                    humidity TEXT,
                    temperature TEXT,
                    pressure TEXT,
                    timestamp TEXT
                )
                """
            )
    finally:
        conn.close()


def get_device_by_id(device_id):
    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM devices WHERE id = %s", (device_id,))
            device = cursor.fetchone()
            return device
    finally:
        conn.close()


def get_devices():
    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM devices")
            devices = cursor.fetchall()
            return devices
    finally:
        conn.close()


def create_device(device_id, name, status, location, created_at):
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO devices (id, name, status, location, created_at) VALUES (%s, %s, %s, %s, %s)",
                (device_id, name, status, location, created_at),
            )
    finally:
        conn.close()


def update_device(device_id, name, status, location):
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                "UPDATE devices SET name = %s, status = %s, location = %s WHERE id = %s",
                (name, status, location, device_id),
            )
    finally:
        conn.close()


def delete_device(device_id):
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.execute("DELETE FROM devices WHERE id = %s", (device_id,))
    finally:
        conn.close()


def get_record_by_id(record_id):
    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM records WHERE id = %s", (record_id,))
            record = cursor.fetchone()
            return record
    finally:
        conn.close()


def get_records():
    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM records")
            records = cursor.fetchall()
            return records
    finally:
        conn.close()


def create_record(id, device_id, humidity, temperature, pressure, timestamp):
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO records (id, device_id, humidity, temperature, pressure, timestamp) VALUES (%s, %s, %s, %s, %s, %s)",
                (id, device_id, humidity, temperature, pressure, timestamp),
            )
    finally:
        conn.close()


def create_records(records):
    conn = connect_db()
    try:
        with conn, conn.cursor() as cursor:
            cursor.executemany(
                "INSERT INTO records (id, device_id, humidity, temperature, pressure, timestamp) VALUES (%s, %s, %s, %s, %s, %s)",
                records,
            )
    finally:
        conn.close()
