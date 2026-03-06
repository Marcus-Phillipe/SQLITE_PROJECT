from connection_weather import get_connection

conn = get_connection()
cursor = conn.cursor()



# CONSULTA REFINADA - ANOS E MESES EM QUE OUVERAM A OCORRÊNCIA DE TORNADOS, EM ORDEM CRECENTE

cursor.execute("""SELECT year,month, COUNT(*) AS record_count FROM dados_estacao
               WHERE tornado = 1 
               GROUP BY year,month
               ORDER BY year,month""")

anos_tornados = cursor.fetchall()
for ano in anos_tornados: 
    print(f"Ano / Mês / Ocorrência : {ano}")