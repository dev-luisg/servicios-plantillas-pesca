import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        user="postgres",
        password="admin",
        dbname="sedener_gasolina"
    )
    print("Conexión exitosa")
    conn.close()
except Exception as e:
    print("Error de conexión:", e)