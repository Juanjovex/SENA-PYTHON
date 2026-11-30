import mysql.connector


def conetar():
    database = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="master_python",
        port=3306
    )

    cursor = database.cursor(buffered=True)

    return [database, cursor]