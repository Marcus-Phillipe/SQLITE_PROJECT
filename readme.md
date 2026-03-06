<h1>📊 Rexon Metals & Weather Station Data Project</h1>

Projeto simples em Python + SQLite3 para manipulação e consulta de dados provenientes de bancos públicos do GitHub.

O projeto realiza conexão com bancos SQLite, execução de consultas personalizadas, inserção de dados e exploração das tabelas dos bancos:

rexon_metals.db
weather_station.db

<h3> 🚀 Tecnologias utilizadas </h3>

🐍 Python 3

🗄 SQLite3

📁 Pathlib

🔎 SQL Queries

📂 Estrutura do Projeto
project/
│
├── Rexon_db
├──── cidade_cliente.py
├──── colunas.py
├──── connection_rexon.py
├──── inserção_dados.py
├──── preço_tributato
├──── rexon_metals.db
|
├── Weather_db
├──── anos_direntes.py
├──── connetion_weather.py
├──── tabelas.py
├──── tornados.py
├──── velocidade_vento.py
├──── weather_stations.db
│
└── README.md

<h3>🗄 Bancos de Dados</h3>

Este projeto utiliza dois bancos de dados SQLite públicos:

## 📥 Download dos Bancos de Dados

| Database | Download |
|--------|--------|
| Rexon Metals | [Baixar](./Rexon_DB/rexon_metals.db) |
| Weather Station | [Baixar](./Weather_DB/weather_station.db) |

<h3>🔩 Rexon Metals Database</h3>

Contém dados relacionados a clientes e operações da empresa fictícia Rexon Metals.

Exemplo de dados:

clientes

endereços

regiões

estados

<h3>🌦 Weather Station Database</h3>

Contém registros de estações meteorológicas com dados climáticos.

Exemplo de informações:

temperatura

umidade

localização da estação

data de coleta

<h3>⚙️ Funcionalidades</h3>

O projeto permite:

✔ Conectar aos bancos SQLite
✔ Listar tabelas existentes
✔ Visualizar colunas de uma tabela
✔ Executar consultas personalizadas
✔ Inserir novos registros
✔ Explorar dados para aprendizado de SQL

> ⚠️ Os bancos de dados utilizados neste projeto são datasets públicos
> utilizados para fins educacionais e prática de SQL.