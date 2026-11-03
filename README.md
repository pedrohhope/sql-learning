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

## Os bancos de dados

Cada desafio diz no `meta.json` (campo `domain`) qual banco usa. As tabelas e
colunas ficam em `data/<domínio>/schema.sql` e os dados em `data/<domínio>/seed.sql`.
Consulte esses arquivos para saber os nomes exatos das tabelas e colunas antes de
escrever sua query.

- **`loja`** — e-commerce: `categories`, `products`, `customers`, `orders`, `order_items`.
- **`escola`** — escola: `classes` (turmas), `teachers` (professores), `courses`
  (disciplinas), `students` (alunos), `enrollments` (matrículas) e `grades` (notas
  e faltas por bimestre).

  ```
  classes ─< students ─< enrollments >─ courses >─ teachers
                              │
                              └─< grades (term, score, absences)
  ```

## Módulos

Cada módulo usa um "lugar" (banco de dados) e um tema, no padrão
`NN_<banco>_<tema>`.

| Módulo | Banco | Assunto | Desafios |
|---|---|---|---|
| `01_select_basico` | loja | SELECT, alias, DISTINCT, LIMIT | 10 (fácil) |
| `02_loja_joins_group_by` | loja | JOIN de várias tabelas, GROUP BY/HAVING, matriz cidade × status | 3 (médio/difícil) |
| `03_escola_joins_group_by` | escola | JOINs de até 6 tabelas, HAVING, matrizes (pivô com `CASE WHEN`), `CROSS JOIN` | 13 (médio/difícil) |

"Matriz" quer dizer transformar linhas em colunas: uma linha por
turma/cidade/aluno e uma coluna por bimestre/status/disciplina, usando agregação
condicional como `SUM(CASE WHEN ... THEN ... ELSE 0 END)`.

## Para o mentor: gabaritos

Os gabaritos ficam em `solutions/<módulo>/<desafio>.sql` (pasta fora do git).
Com a pasta presente, `pytest tests/test_solutions.py` confere cada gabarito
contra o `expected_output.json` do desafio. Sem ela, esses testes são pulados.

## Ver seu progresso

```bash
python scripts/progresso.py
```

Mostra pontos, nível e quais tópicos ainda faltam.

## Rodar todos os testes

```bash
pytest
```
