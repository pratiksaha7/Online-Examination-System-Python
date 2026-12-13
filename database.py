import mysql.connector
from mysql.connector import Error


HOST = "localhost"
USER = "root"
PASSWORD = "your_password"
DATABASE = "online_exam"


def get_connection():
    try:

        connection = mysql.connector.connect(
            host=HOST,
            user=USER,
            password=PASSWORD,
            database=DATABASE
        )

        return connection

    except Error as e:
        print("Database Connection Error:", e)
        return None


def create_tables():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS results(

            id INT AUTO_INCREMENT PRIMARY KEY,

            student_name VARCHAR(100),

            score INT,

            total_questions INT,

            percentage DECIMAL(5,2),

            grade VARCHAR(5),

            status VARCHAR(10),

            exam_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

    """)

    connection.commit()

    cursor.close()
    connection.close()


def save_result(
        student_name,
        score,
        total_questions,
        percentage,
        grade,
        status
):

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """

        INSERT INTO results

        (
            student_name,
            score,
            total_questions,
            percentage,
            grade,
            status
        )

        VALUES (%s,%s,%s,%s,%s,%s)

    """

    values = (
        student_name,
        score,
        total_questions,
        percentage,
        grade,
        status
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()


def get_leaderboard(limit=10):

    connection = get_connection()

    if connection is None:
        return []

    cursor = connection.cursor()

    cursor.execute(f"""

        SELECT
            student_name,
            score,
            percentage,
            grade

        FROM results

        ORDER BY score DESC

        LIMIT {limit}

    """)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data


def get_total_students():

    connection = get_connection()

    if connection is None:
        return 0

    cursor = connection.cursor()

    cursor.execute("""

        SELECT COUNT(*)
        FROM results

    """)

    count = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return count


def get_average_score():

    connection = get_connection()

    if connection is None:
        return 0

    cursor = connection.cursor()

    cursor.execute("""

        SELECT AVG(score)
        FROM results

    """)

    result = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return round(result if result else 0, 2)


if __name__ == "__main__":

    create_tables()

    print("Database Ready.")