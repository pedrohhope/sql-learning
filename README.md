# SQL Learning

Desafios de SQL com correção automática via testes (pytest) para praticar
SQL e o fluxo de trabalho com Git/GitHub.

## Como começar

**Linux/Mac:**

```bash
git clone <url-do-repo>
cd sql-learning
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**

```powershell
git clone <url-do-repo>
cd sql-learning
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> No Windows, os comandos `python scripts/run_query.py ...`, `pytest` e
> `python scripts/progresso.py` são exatamente os mesmos do Linux/Mac — a
> diferença fica só na ativação da venv acima.

## Como resolver um desafio

1. Veja a lista de pastas em `challenges/`. Cada uma tem um `README.md` com o
   enunciado.
2. Edite o arquivo `answer.sql` da pasta do desafio com a sua query.
3. Quer ver o resultado da sua query antes de rodar o teste? Use:

```bash
python scripts/run_query.py challenges/01_select_basico/01_select_tudo
```

4. Rode o teste daquele desafio:

```bash
pytest challenges/01_select_basico/01_select_tudo -v
```

5. Quando passar, siga o fluxo descrito em `docs/workflow-git.md` para subir
   sua solução via Pull Request.

## O banco de dados

Os desafios usam um banco de dados fictício de uma loja. As tabelas e colunas estão
definidas em `data/loja/schema.sql`, e os dados de exemplo em `data/loja/seed.sql`.
Consulte esses arquivos para saber os nomes exatos das tabelas e colunas antes de
escrever sua query.

## Ver seu progresso

```bash
python scripts/progresso.py
```

Mostra pontos, nível e quais tópicos ainda faltam.

## Rodar todos os testes

```bash
pytest
```
