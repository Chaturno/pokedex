from db.database import get_connection

connection = get_connection()
try:
    cursor = connection.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")
    tables = cursor.fetchall()

    for table in tables:
        nom_table = table[0]
        cursor.execute(f"DELETE FROM {nom_table}")
        print("Table vidée :", nom_table)

    connection.commit()
finally:
    connection.close()

print("Toutes les données ont été supprimées.")
