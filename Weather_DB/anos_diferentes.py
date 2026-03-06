from connection_weather import get_connection

conn = get_connection()
cursor = conn.cursor()

# CONSULTA REFINADA - ANO ESPECÍFICO

cursor.execute("""
               SELECT * FROM dados_estacao
               WHERE year = 2009;
               """)

anos = cursor.fetchall()
for ano in anos:
    print(ano)

# CUNSULTA REFINADA - ANOS ENTRE 2006 - 2008

cursor.execute("""
               SELECT station_number FROM dados_estacao
               WHERE year >= 2006 AND year <= 2008
               """)
numero_est = cursor.fetchall()

for numero in numero_est:
    print(numero)