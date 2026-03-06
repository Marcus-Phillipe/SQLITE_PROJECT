from connection_rexon import get_connection


conn = get_connection()
cursor = conn.cursor()

# COLUNAS DA TEBELA

cursor.execute("""
               
            PRAGMA table_info(clientes)
""")

colunas = cursor.fetchall()
for coluna in colunas:
    print(coluna[1])