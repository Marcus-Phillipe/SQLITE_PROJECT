from connection_weather import get_connection 

conn = get_connection()
cursor = conn.cursor()

# TABELAS DO BANCO DE DADOS

cursor.execute("""
               SELECT name
               FROM sqlite_master
               WHERE type='table';  
               
""")
tabelas = cursor.fetchall()
for tabela in tabelas:
    print(tabela[0])




