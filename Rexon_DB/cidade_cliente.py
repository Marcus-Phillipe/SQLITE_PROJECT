from connection_rexon import get_connection

conn = get_connection()
cursor = conn.cursor()


# PESQUISA REFINADA - cidade-cliente

cursor.execute("""
               SELECT clientes_id, cidade 
               FROM clientes
               """)
cidade_cliente = cursor.fetchall()

for cidades in cidade_cliente:
    print(cidades)