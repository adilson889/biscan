# Documentação da API — BIScan

## Base URL

```text
http://127.0.0.1:5000
```

A API utiliza JSON nas respostas e `multipart/form-data` no envio da imagem.

## Endpoint

### Extrair dados do documento

```http
POST /api/v1/
```

### Corpo da requisição

Envie a imagem no campo `image`:

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---:|---|
| `image` | arquivo | Sim | Imagem contendo o código legível do Bilhete de Identidade |

Formatos comuns suportados pelo Pillow podem ser enviados, como JPG e PNG.

## Exemplo com cURL

```bash
curl -X POST \
  -F "image=@bilhete.jpg" \
  http://127.0.0.1:5000/api/v1/
```

## Resposta de sucesso

Se o arquivo for recebido e os dados forem processados, a API retorna:

```json
{
  "message": "Dados extraidos com sucess!",
  "data": {
    "nome": "Nome Apelido",
    "provincia": "LUANDA",
    "nif": "000000000",
    "emitido_em": "29/09/2022",
    "expira_em": "28/09/2027",
    "data_nascimento": "05/12/2004"
  }
}
```

Os campos são definidos pelo modelo `User` em `src/core/schema.py`.

## Resposta sem arquivo

Quando o campo `image` não é enviado:

```json
{
  "message": "Arquivo Não encontrado!",
  "data": {}
}
```

## Observações

- O endpoint não retorna códigos HTTP específicos para os resultados de validação; as respostas atuais usam o comportamento padrão do Flask.
- A extração depende da qualidade da imagem e da legibilidade do código.
- Para obter todos os dados esperados, o conteúdo decodificado deve seguir o formato reconhecido pelo serviço.
