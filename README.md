📦 PKG Manager API & Console

<p align="center">"Python" (https://img.shields.io/badge/Python-3.x-blue?logo=python)
"Flask" (https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
"REST API" (https://img.shields.io/badge/API-REST-success)
"Linux" (https://img.shields.io/badge/Linux-Compatible-FCC624?logo=linux&logoColor=black)
"Termux" (https://img.shields.io/badge/Termux-Supported-000000?logo=termux)
"License" (https://img.shields.io/badge/License-MIT-green)

</p>Uma interface Web moderna e uma API REST desenvolvidas em Python + Flask para gerenciar remotamente o gerenciador de pacotes pkg do Termux e sistemas Linux compatíveis.

O projeto oferece uma forma simples e intuitiva de instalar, remover e listar pacotes diretamente pelo navegador ou através de requisições HTTP, além de acompanhar toda a saída dos comandos em tempo real.

---

📑 Índice

- "✨ Recursos" (#-recursos)
- "🏗 Arquitetura" (#-arquitetura)
- "📁 Estrutura do Projeto" (#-estrutura-do-projeto)
- "⚙ Requisitos" (#-requisitos)
- "🚀 Instalação" (#-instalação)
- "▶ Como Executar" (#-como-executar)
- "🌐 Endpoints da API" (#-endpoints-da-api)
- "📡 Exemplos com cURL" (#-exemplos-com-curl)
- "🛠 Tecnologias" (#-tecnologias)
- "⚠ Observações" (#-observações)
- "🎯 Objetivo" (#-objetivo)
- "📄 Licença" (#-licença)

---

✨ Recursos

✅ Dashboard Web moderno

✅ Interface responsiva

✅ Instalação de pacotes

✅ Remoção de pacotes

✅ Listagem dos pacotes instalados

✅ Console em tempo real

✅ Exibição de stdout

✅ Exibição de stderr

✅ API RESTful

✅ Integração com scripts

✅ Compatível com Termux

✅ Compatível com Linux

---

🏗 Arquitetura

                Navegador
                     │
                     ▼
            Interface Web (HTML)
                     │
                     ▼
              Flask Application
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
   Dashboard Web             REST API
        │                         │
        └────────────┬────────────┘
                     ▼
               pkg_api.py
                     │
                     ▼
          Gerenciador de Pacotes
                  (pkg)
                     │
                     ▼
            Sistema Operacional
        (Termux / Linux Compatível)

---

📁 Estrutura do Projeto

HollTest/
│
├── main.py
│
└── api/
    ├── __init__.py
    ├── pkg_api.py
    └── static/
        └── index.html

---

⚙ Requisitos

- Python 3
- Flask
- Flask-CORS
- Termux
- Linux (compatível)
- Gerenciador de pacotes pkg

---

🚀 Instalação

Atualizar o sistema

pkg update && pkg upgrade -y

Instalar Python

pkg install python -y

Instalar as dependências

pip install flask flask-cors

---

▶ Como Executar

Na pasta raiz do projeto execute:

python main.py

Depois abra o navegador:

http://127.0.0.1:5000/

---

🌐 Endpoints da API

Método| Endpoint| Descrição
GET| /| Interface Web
GET| /installed| Lista todos os pacotes instalados
POST| /install/<package>| Instala um pacote
POST| /delete/<package>| Remove um pacote

---

📡 Exemplos com cURL

Listar pacotes

curl http://127.0.0.1:5000/installed

---

Instalar Git

curl -X POST http://127.0.0.1:5000/install/git

---

Instalar Python

curl -X POST http://127.0.0.1:5000/install/python

---

Remover Git

curl -X POST http://127.0.0.1:5000/delete/git

---

🛠 Tecnologias

- Python
- Flask
- Flask-CORS
- HTML5
- CSS3
- JavaScript
- REST API
- Termux
- Linux
- pkg

---

⚠ Observações

- Os nomes dos pacotes diferenciam letras maiúsculas e minúsculas.
- Utilize sempre nomes em letras minúsculas.

Exemplos:

git
curl
python
nano
vim
wget

---

🎯 Objetivo

O objetivo deste projeto é oferecer uma forma simples, rápida e intuitiva de administrar o gerenciador de pacotes pkg através de uma interface gráfica moderna e de uma API REST, permitindo integrações com outras aplicações, automações e scripts.

O projeto busca facilitar a administração do ambiente Termux, tornando tarefas comuns mais acessíveis tanto para usuários iniciantes quanto para desenvolvedores.

---

🚧 Possíveis Melhorias Futuras

- Autenticação por Token
- Histórico de comandos
- Atualização automática de pacotes
- Pesquisa de pacotes disponíveis
- Instalação em lote
- Remoção em lote
- Tema claro/escuro
- Monitoramento do uso de CPU e memória
- Logs persistentes
- Suporte a Docker
- Suporte a múltiplos usuários

---

📄 Licença

Este projeto está licenciado sob a MIT License.

Sinta-se livre para utilizar, modificar e distribuir este projeto conforme os termos da licença.

---

🤝 Contribuições

Contribuições são sempre bem-vindas!

Caso encontre algum problema ou tenha sugestões de melhorias:

- Abra uma Issue
- Envie um Pull Request
- Compartilhe ideias para novas funcionalidades

---

⭐ Apoie o Projeto

Se este projeto foi útil para você, considere deixar uma ⭐ no repositório.

Isso ajuda outras pessoas a encontrarem o projeto e incentiva seu desenvolvimento.

---

<p align="center">PKG Manager API & Console

Gerenciamento moderno do pkg via Dashboard Web + API REST utilizando Python e Flask.

Em Desenvolvimento ❤️ para a comunidade Termux.

</p>
