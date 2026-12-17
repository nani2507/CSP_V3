import sqlite3


def init_db():

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS complaints(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        registered_on TEXT,

        english_name TEXT,

        telugu_name TEXT,

        phone TEXT,

        subject TEXT,

        audio_path TEXT,

        telugu_complaint TEXT,

        english_complaint TEXT

    )

    """)

    conn.commit()

    conn.close()


def save_complaint(

    registered_on,

    english_name,

    telugu_name,

    phone,

    subject,

    audio_path,

    telugu_complaint,

    english_complaint

):

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO complaints(

            registered_on,

            english_name,

            telugu_name,

            phone,

            subject,

            audio_path,

            telugu_complaint,

            english_complaint

        )

        VALUES(?,?,?,?,?,?,?,?)

        """,

        (

            registered_on,

            english_name,

            telugu_name,

            phone,

            subject,

            audio_path,

            telugu_complaint,

            english_complaint

        )

    )

    complaint_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return complaint_id

def get_complaints():

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM complaints

        ORDER BY id DESC

        """

    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_complaint_by_id(complaint_id):

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM complaints

        WHERE id=?

        """,

        (complaint_id,)

    )

    row = cursor.fetchone()

    conn.close()

    return row

def update_audio_path(complaint_id, audio_path):

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    cursor.execute(

        """

        UPDATE complaints

        SET audio_path = ?

        WHERE id = ?

        """,

        (audio_path, complaint_id)

    )

    conn.commit()

    conn.close()
from datetime import datetime

def get_statistics():

    conn = sqlite3.connect("complaints.db")

    cursor = conn.cursor()

    # Total complaints
    cursor.execute(
        "SELECT COUNT(*) FROM complaints"
    )

    total_cases = cursor.fetchone()[0]

    today = datetime.now().strftime("%d-%m-%Y")

    # Today's complaints
    cursor.execute(
        """
        SELECT COUNT(*)
        FROM complaints
        WHERE registered_on LIKE ?
        """,
        (f"{today}%",)
    )

    today_cases = cursor.fetchone()[0]

    current_month = datetime.now().strftime("%m-%Y")

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM complaints
        WHERE registered_on LIKE ?
        """,
        (f"%-{current_month}%",)
    )

    month_cases = cursor.fetchone()[0]

    conn.close()

    return total_cases, today_cases, month_cases