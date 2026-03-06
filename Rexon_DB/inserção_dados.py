from connection_rexon import get_connection


conn = get_connection()
cursor = conn.cursor()

# INSERÇÃO DE DADOS 

dados = [('Metalúrgica Brasil', 'Sudeste', 'Rua das Indústrias, 245', 'Campinas', 'SP', 13045000),('Transportadora Horizonte', 'Sul', 'Avenida das Torres, 1020', 'Curitiba', 'PR', 81200000),('Construtora Nova Era', 'Nordeste', 'Rua do Comércio, 78', 'Recife', 'PE', 50030000)]

cursor.executemany("""INSERT INTO clientes (nome, região, endereço, cidade, estado, cep)
               VALUES (?,?,?,?,?,?);""", dados)

conn.commit()
conn.close()

