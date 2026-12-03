import sqlite3

DATABASE_NAME = "learner.db"


def connect_db():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    connection = connect_db()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS learners (
                learner_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                programme TEXT NOT NULL,
                quiz_mark INTEGER NOT NULL,
                learner_type TEXT NOT NULL,
                registered_on TEXT NOT NULL,
                outcome TEXT NOT NULL,
                fee REAL NOT NULL,
                follow_up_date TEXT NOT NULL
            )
        """)

        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def add_learner(learner):
    connection = connect_db()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO learners (
                learner_id, name, programme, quiz_mark,
                learner_type, registered_on, outcome,
                fee, follow_up_date
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            learner["learner_id"],
            learner["name"],
            learner["programme"],
            learner["quiz_mark"],
            learner["learner_type"],
            learner["registered_on"],
            learner["outcome"],
            learner["fee"],
            learner["follow_up_date"]
        ))

        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_learners():
    connection = connect_db()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM learners")
        return cursor.fetchall()

    finally:
        connection.close()


def find_learner(learner_id):
    connection = connect_db()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM learners WHERE learner_id = ?",
            (learner_id,)
        )

        return cursor.fetchone()

    finally:
        connection.close()


def update_quiz_mark(learner_id, new_mark, outcome):
    connection = connect_db()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE learners
            SET quiz_mark = ?, outcome = ?
            WHERE learner_id = ?
        """, (new_mark, outcome, learner_id))

        connection.commit()
        return cursor.rowcount

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_learner(learner_id):
    connection = connect_db()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM learners WHERE learner_id = ?",
            (learner_id,)
        )

        connection.commit()
        return cursor.rowcount

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def import_learners(learners):
    connection = connect_db()

    try:
        cursor = connection.cursor()

        for learner in learners:
            cursor.execute("""
                INSERT OR IGNORE INTO learners (
                    learner_id, name, programme, quiz_mark,
                    learner_type, registered_on, outcome,
                    fee, follow_up_date
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                learner["learner_id"],
                learner["name"],
                learner["programme"],
                learner["quiz_mark"],
                learner["learner_type"],
                learner["registered_on"],
                learner["outcome"],
                learner["fee"],
                learner["follow_up_date"]
            ))

        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()
