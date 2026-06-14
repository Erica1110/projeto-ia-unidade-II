# 🎬 CineBot — Robô de Atendimento de Indicação de Filmes

Robô de atendimento desenvolvido em Python para a disciplina de Inteligência Artificial. Responde perguntas relacionadas a indicações de filmes por gênero e informações sobre cinema, acessível via navegador web.

---

## 📁 Estrutura do Projeto

```
robo-indicador-filmes/
│
├── static/
│   ├── index.html        # interface do chat no navegador
│   └── chat.js           # lógica do frontend em JavaScript
│
├── treinamento.py        # treina o ChatterBot com o config.json
├── robo.py               # servidor Flask que expõe o bot como serviço
├── testes.py             # testes automatizados em Python
├── config.json           # perguntas, variações e respostas
└── requirements.txt      # dependências do projeto
```

---

## ⚙️ Requisitos

- Python 3.10+

### Instalação das dependências

```bash
pip install -r requirements.txt
```

---

## ▶️ Como executar

### 1. Treinar o robô
Execute apenas uma vez, ou sempre que alterar o `config.json`:

```bash
python treinamento.py
```

### 2. Subir o servidor

```bash
python robo.py
```

### 3. Acessar no navegador

```
http://localhost:5000
```

### 4. Rodar os testes

```bash
python -m unittest testes.py -v
```

---

## 💬 Perguntas que o robô responde

| # | Tema |
|---|---|
| 1 | Indicação de filme de ação |
| 2 | Indicação de filme de terror |
| 3 | Indicação de filme de comédia |
| 4 | Indicação de filme de drama |
| 5 | Indicação de filme de animação |
| 6 | Indicação de filme de ficção científica |
| 7 | Melhor filme de todos os tempos |
| 8 | Gêneros disponíveis |
| 9 | Filme para assistir em família |
| 10 | Definição de ficção científica |

> Cada pergunta possui ao menos 3 variações configuradas no `config.json`.

---

## 🧪 Testes

Os testes cobrem todas as saudações e perguntas definidas no `config.json`, utilizando um banco de dados separado (`cinebot_teste.sqlite3`) que é removido automaticamente ao final.

---

## 📝 Observações

- Todas as perguntas e respostas são configuradas exclusivamente via `config.json`, sem nada hardcoded no código.
- O robô é construído com a biblioteca **ChatterBot** e servido via **Flask**.
- A interface do chat é desenvolvida em **JavaScript** puro, sem frameworks externos.