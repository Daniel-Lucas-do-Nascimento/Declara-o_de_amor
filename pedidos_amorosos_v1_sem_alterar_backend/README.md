# Sistema de Pedidos Amorosos Para pessoas super Tímidas — versão 1.0

## Backend original preservado
Os arquivos `main.py`, `utills.py` e `service.py` foram mantidos com o código original fornecido. A integração web foi colocada em `api.py`, um arquivo separado.

A API reutiliza `escolha_frases_casamento()` e `escolha()` do seu `utills.py`. Como `escolha()` imprime uma mensagem, a API captura essa saída e a devolve ao navegador sem editar sua função.

## Executar
No terminal, dentro desta pasta:
```bash
pip install -r requirements.txt
python api.py
```
Mantenha a API aberta e abra `frontend/index.html` no navegador.

## Hospedagem
O GitHub Pages hospeda o frontend. A API Flask precisa ser hospedada separadamente. Depois, altere `API_URL` em `frontend/script.js` para a URL pública da API.
