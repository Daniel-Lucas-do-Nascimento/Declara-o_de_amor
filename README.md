# Sistema de Pedidos Amorosos — versão 1.0

Nesta versão, somente a função **Pedido de casamento** está implementada.

## Estrutura

- `api.py`: API Flask que recebe os dados do frontend e devolve JSON.
- `service.py`: regras da função de casamento.
- `utills.py`: seleção aleatória das frases.
- `frontend/`: interface HTML, CSS e JavaScript.

## Como executar

1. Abra o terminal na pasta do projeto.
2. Crie um ambiente virtual (opcional, mas recomendado):
   `python -m venv venv`
3. Ative o ambiente virtual no Windows:
   `venv\\Scripts\\activate`
4. Instale as dependências:
   `pip install -r requirements.txt`
5. Inicie a API:
   `python api.py`
6. Com a API rodando, abra `frontend/index.html` no navegador.

A API ficará disponível em `http://127.0.0.1:5000`.

## Rotas da API

### `POST /api/casamento`

Envia:
```json
{ "nome": "Maria" }
```

Retorna:
```json
{ "nome": "Maria", "frase": "..." }
```

### `POST /api/casamento/resposta`

Envia:
```json
{ "resposta": "sim" }
```

Aceita `sim` ou `nao` e retorna uma mensagem.

### `GET /api/health`

Verifica se a API está online.

## Observação

O frontend e a API precisam estar acessíveis ao mesmo tempo. Para publicar o site, não basta usar GitHub Pages: o backend Flask também precisa ser hospedado em um serviço que execute Python. Nesse caso, altere `API_URL` em `frontend/script.js` para o endereço público da API.
