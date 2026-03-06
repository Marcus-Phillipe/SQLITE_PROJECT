from connection_rexon import get_connection


conn = get_connection()
cursor = conn.cursor()

# PESQUISA REFINDA - PREÇO TRIBUTADO

cursor.execute("""
            SELECT PRODUCT_ID,
            DESCRIPTION, 
            PRICE,
            PRICE * 1.05 AS TAXED_PRICE
            FROM produto
            """
)
preço_tx = cursor.fetchall()

for preço in preço_tx:
    print(preço)