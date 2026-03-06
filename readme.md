<h1>📊 Rexon & Weather Station Data Project</h1>

Projeto simples em Python + SQLite3 para manipulação e consulta de dados provenientes de bancos públicos do GitHub.

O projeto realiza conexão com bancos SQLite, execução de consultas personalizadas, inserção de dados e exploração das tabelas dos bancos:

rexon_metals.db

weather_station.db

<h3>🚀 Tecnologias utilizadas</h3>

🐍 Python 3

🗄 SQLite3

📁 Pathlib

🔎 SQL Queries

<h3>📂 Estrutura do Projeto</h3>

SQLITE_PROJECT/
│
├─── Rexon_DB
├── cidade_cliente.py
├── colunas.py
├── connection_rexon.py
├── inserção_dados.py
├── preço_tributado.py
|
├─── Weather_db
├── anos.diferentes.py
├── connection_weather.py
├── tabelas.py
├── tornados.py
├── velocidade_vento.py
└── README.md

<h3>🗄 Bancos de Dados</h3>

Este projeto utiliza dois bancos de dados SQLite públicos:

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

## 📥 Download dos Bancos de Dados

| Database | Download |
|--------|--------|
| Rexon Metals | [Baixar](./Rexon_DB/rexon_metals.db) |
| Weather Station | [Baixar](./Weather_DB/weather_station.db) |

> ⚠️ Os bancos de dados utilizados neste projeto são datasets públicos
> utilizados para fins educacionais e prática de SQL.