from connection_weather import get_connection

conn = get_connection()
cursor = conn.cursor()

# CONSULTA COM CONDIÇÕES - NÍVEL DE VELOCIDADE DO VENTO

cursor.execute("""SELECT report_code, year,month,day,wind_speed,
               CASE
               WHEN wind_speed >= 10 THEN 'Rápido' 
               WHEN wind_speed >= 5 AND wind_speed < 9  THEN 'Moderado'
               ELSE 'Fraco'
               END as wind_severity
               FROM dados_estacao
               """)

nivel_vento = cursor.fetchall()
for nivel in nivel_vento: 
    print(f"Ano / Mês / Dia / Nível : {nivel}")
