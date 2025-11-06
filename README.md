🎬 API de Recomendação de Filmes com Flask

Um sistema completo de recomendação de filmes desenvolvido em Python + Flask, com integração via API REST e uma interface web simples em HTML, CSS e JavaScript.

🚀 Funcionalidades

API REST que fornece recomendações de filmes similares

Interface web para selecionar um filme e visualizar sugestões

Modelo de Machine Learning treinado com um dataset simulado

Testes automatizados com pytest

Estrutura modular e pronta para deploy

🧠 Tecnologias Utilizadas

Python 3.13+

Flask

scikit-learn

pandas

joblib

HTML / CSS / JS

📂 Estrutura do Projeto
API_recomendacao_filmes/
│
├── api/
│   ├── __init__.py
│   ├── app.py
│   └── routes.py
│
├── model/
│   ├── treinar_modelo.py
│   └── recomendador.pkl
│
├── data/
│   └── filmes.csv
│
├── web/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── test_api.py
│   └── test_request.py
│
├── requirements.txt
└── README.md
⚙️ Instalação

1️⃣ Clone o repositório:

git clone https://github.com/seuusuario/API_recomendacao_filmes.git
cd API_recomendacao_filmes

2️⃣ Crie o ambiente virtual:

python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows

3️⃣ Instale as dependências:

pip install -r requirements.txt

4️⃣ Gere o modelo treinado:

python model/treinar_modelo.py

5️⃣ Inicie o servidor Flask:

python -m api.app

6️⃣ Acesse:

Interface Web → http://127.0.0.1:5000

API Endpoint → http://127.0.0.1:5000/api/filmes

🧩 Endpoints Principais
Método	Endpoint	Descrição
GET	/api/filmes	Lista todos os filmes disponíveis
POST	/api/recomendar	Retorna recomendações com base em um filme selecionado

Exemplo de requisição:

curl -X POST http://127.0.0.1:5000/api/recomendar \
     -H "Content-Type: application/json" \
     -d '{"Filme": "Matrix"}'
🧪 Testes

Execute todos os testes com:

pytest -v
🖥️ Deploy

O projeto pode ser facilmente implantado em serviços como:

Render

Railway

Deta Space

Basta definir a variável de ambiente:

FLASK_APP=api.app

E rodar:

flask run --host=0.0.0.0 --port=8080
📜 Licença

Este projeto está sob a licença MIT.
Sinta-se à vontade para estudar, modificar e evoluir o sistema.

Autor: Higor Gabriel 👨‍💻
Objetivo: Projeto de portfólio Python – Ciência de Dados & APIs