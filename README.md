# BIScan

## Apresentação

O **BIScan** é uma API desenvolvida em Python para extrair dados de um Bilhete de Identidade angolano a partir de uma imagem. A aplicação lê o código presente no documento e organiza as informações numa resposta JSON.

## Sobre

O projeto foi construído com Flask e utiliza processamento de imagem e leitura de códigos para automatizar a captura de dados pessoais. A leitura é feita pelo serviço principal em `src/core/services.py`, enquanto o endpoint HTTP é definido em `src/app/routes/api.py`.

## Objetivo

O objetivo do BIScan é simplificar a obtenção estruturada de dados de identificação, evitando o preenchimento manual das informações presentes no Bilhete de Identidade.

Os dados extraídos incluem, quando disponíveis:

- Nome
- Província
- NIF
- Data de nascimento
- Data de emissão
- Data de validade

## Tecnologias

- Python 3.12
- Flask
- Flask-CORS
- Pydantic
- Pillow
- pyzbar
- Gunicorn
- uv

## Estrutura do projeto

```text
.
├── src/
│   ├── app/
│   │   ├── routes/
│   │   │   └── api.py
│   │   └── __init__.py
│   └── core/
│       ├── schema.py
│       └── services.py
├── pyproject.toml
└── README.md
```

## Instalação

Pré-requisitos: Python 3.12 e `uv`.

```bash
uv sync
```

## Execução

Entre na pasta `src` e execute a aplicação Flask:

```bash
cd src
flask --app app run --debug
```

Por padrão, a API ficará disponível em:

```text
http://127.0.0.1:5000
```

## Documentação da API

Os endpoints, formatos de requisição e exemplos de resposta estão documentados em [API.md](API.md).

## Uso rápido

```bash
curl -X POST \
  -F "image=@caminho/para/a/imagem.jpg" \
  http://127.0.0.1:5000/api/v1/
```

> **Privacidade:** esta API trata dados pessoais e sensíveis. Utilize-a apenas com autorização e aplique medidas adequadas de segurança e proteção de dados em ambientes de produção.