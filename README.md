# SQL Learning

Desafios de SQL com correção automática via testes (pytest) para praticar
SQL e o fluxo de trabalho com Git/GitHub.

## Como começar

```bash
git clone <url-do-repo>
cd sql-learning
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Como resolver um desafio

1. Veja a lista de pastas em `challenges/`. Cada uma tem um `README.md` com o
   enunciado.
2. Edite o arquivo `answer.sql` da pasta do desafio com a sua query.
3. Rode o teste daquele desafio:

```bash
pytest challenges/01_select_basico/01_select_tudo -v
```

4. Quando passar, siga o fluxo descrito em `docs/workflow-git.md` para subir
   sua solução via Pull Request.

## Ver seu progresso

```bash
python scripts/progresso.py
```

Mostra pontos, nível e quais tópicos ainda faltam.

## Rodar todos os testes

```bash
pytest
```
