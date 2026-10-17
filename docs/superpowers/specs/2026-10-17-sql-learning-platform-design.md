# SQL Learning Platform — Design Spec

Data: 2026-10-17

## 1. Objetivo

Criar um projeto para ajudar um amigo a aprender **SQL** e **Git/GitHub** ao mesmo
tempo, através de desafios de SQL com testes automatizados já prontos. O amigo
só escreve a query; o feedback vem do pytest localmente e do GitHub Actions no
PR. O fluxo de entrega (branch → commit → push → PR → review → merge) é a
prática de Git.

Uma camada de gamificação (pontos, nível, progresso por tópico) dá motivação
extra e visibilidade de progresso, sem precisar de infraestrutura externa.

## 2. Não-objetivos

- Não é um curso de SQL com teoria extensa — cada desafio tem um enunciado
  curto, o aprendizado vem da prática e do feedback dos testes/review.
- Não há leaderboard multiplayer nem backend/servidor — é single-player,
  tudo roda local + GitHub Actions.
- Não hospeda banco de dados real — tudo é SQLite, montado em memória a cada
  execução de teste.
- Não esconde a query-solução de forma criptográfica nem usa branch secreta;
  a defesa contra "colar a resposta" é social (é só ele e o mentor) e
  estrutural (o teste compara resultado de dados, não texto de SQL).

## 3. Arquitetura geral

```
sql-learning/
├── README.md                      # visão geral, como clonar e começar
├── docs/
│   └── workflow-git.md            # passo a passo do fluxo git para o aluno
├── requirements.txt                # pytest
├── conftest.py                     # fixtures pytest (ver seção 5)
├── data/
│   ├── loja/
│   │   ├── schema.sql
│   │   └── seed.sql
│   ├── escola/
│   │   ├── schema.sql
│   │   └── seed.sql
│   └── rede_social/
│       ├── schema.sql
│       └── seed.sql
├── challenges/
│   ├── 01_select_basico/
│   │   ├── 01_colunas_e_alias/
│   │   │   ├── README.md
│   │   │   ├── meta.json
│   │   │   ├── answer.sql
│   │   │   ├── expected_output.json
│   │   │   └── test_answer.py
│   │   └── ... (mais desafios do grupo)
│   ├── 02_where_operadores/
│   ├── 03_order_by_limit/
│   ├── 04_joins/
│   ├── 05_group_by_agregacoes/
│   ├── 06_subqueries/
│   ├── 07_ctes/
│   ├── 08_window_functions/
│   ├── 09_union_case_when/
│   └── 10_desafios_mistos/
├── scripts/
│   ├── progresso.py                # dashboard de pontos/nível (ver seção 7)
│   └── generate_expected.py        # ferramenta do mentor (ver seção 6)
├── solutions/                       # queries-gabarito do mentor — NUNCA commitado
├── .gitignore                       # inclui solutions/
└── .github/
    └── workflows/
        └── tests.yml                # roda pytest em cada PR
```

Cada desafio é uma pasta isolada com 4 arquivos fixos. Isso permite que o
"motor" de testes seja genérico (sempre a mesma lógica: ler `answer.sql`,
executar contra o banco certo, comparar com `expected_output.json`) e só o
conteúdo (enunciado, query esperada, dados) mude por desafio.

## 4. Domínios de dados

Para evitar que 100 desafios no mesmo schema fiquem repetitivos, usamos 3
domínios, introduzidos progressivamente:

- **`loja`** (e-commerce): `categories`, `products`, `customers`, `orders`,
  `order_items`. Usado nos grupos 1–6 (SELECT básico até subqueries) — é o
  domínio "principal", o aluno fica bem familiarizado com ele.
- **`escola`** (escola): `students`, `courses`, `enrollments`, `grades`.
  Introduzido no grupo 7 (CTEs) — schema novo, mas simples, para não somar
  dificuldade de domínio + dificuldade de SQL ao mesmo tempo.
- **`rede_social`** (rede social): `users`, `posts`, `follows`, `likes`.
  Introduzido no grupo 8 (window functions) — bom para self-joins e ranking
  (ex: "top 3 posts com mais likes por usuário").

Grupos 9 e 10 reutilizam os domínios já conhecidos (loja principalmente),
focando na sintaxe nova (UNION/CASE) ou em combinar tudo.

Cada schema tem dados suficientes (~30–50 linhas por tabela) para que
filtros/joins/agregações produzam resultados não-triviais (ou seja, queries
erradas devem dar resultado visivelmente diferente do esperado, não
coincidentemente iguais).

## 5. Motor de testes

**`conftest.py`** define fixtures parametrizadas por domínio:

```python
@pytest.fixture
def loja_db():
    conn = sqlite3.connect(":memory:")
    conn.executescript(read("data/loja/schema.sql") + read("data/loja/seed.sql"))
    yield conn
    conn.close()
```

(mesma coisa para `escola_db` e `rede_social_db`)

**`test_answer.py`** de cada desafio é um template pequeno e repetitivo:

```python
import json, pathlib
from support.runner import run_query, assert_same_result

def test_challenge(loja_db):
    answer = pathlib.Path(__file__).parent.joinpath("answer.sql").read_text()
    expected = json.loads(pathlib.Path(__file__).parent.joinpath("expected_output.json").read_text())
    result = run_query(loja_db, answer)
    assert_same_result(result, expected, ordered=False)  # True quando o desafio exige ORDER BY
```

`support/runner.py` (módulo compartilhado) tem a lógica de comparação:
- Normaliza nomes de colunas (case-insensitive) e tipos simples.
- Compara como conjunto de linhas por padrão; desafios de ORDER BY setam
  `ordered=True` para exigir a ordem exata.
- Em caso de falha, imprime um diff legível (linhas esperadas vs obtidas) —
  importante para quem está aprendendo, o erro precisa ensinar algo.

**`meta.json`** por desafio:
```json
{
  "topic": "select_basico",
  "difficulty": "facil",
  "points": 10,
  "domain": "loja"
}
```

Tabela de pontos por dificuldade: `facil=10`, `medio=20`, `dificil=30`,
`misto=40` (grupo 10).

## 6. Fluxo do mentor: criando um desafio (sem vazar a resposta)

1. Mentor escreve a query-solução em `solutions/<desafio>.sql` (pasta
   git-ignored, nunca vai pro repo).
2. Roda `python scripts/generate_expected.py solutions/<desafio>.sql
   --domain loja --out challenges/.../expected_output.json` — isso executa
   a query contra o banco e salva o resultado como JSON.
3. Escreve `README.md` (enunciado), `meta.json` e um `answer.sql` vazio com
   um comentário `-- escreva sua query aqui` para o aluno.
4. Commita tudo exceto `solutions/`.

Esse fluxo garante que o `expected_output.json` é sempre gerado a partir de
uma query real testada, evitando gabaritos errados.

## 7. Gamificação

Sem estado persistente: `scripts/progresso.py` roda `pytest` em todas as
pastas de `challenges/`, coleta quais passaram, soma os pontos via
`meta.json` de cada um, e imprime um dashboard:

```
Pontos: 340/1850   Nível: Padawan SQL (nível 3 de 8)

Progresso por tópico:
  [██████████] SELECT básico        10/10
  [████······] WHERE                 4/10
  [··········] JOINs                 0/15
  ...

Próximo desafio sugerido: challenges/02_where_operadores/05_like
```

Tabela de níveis (thresholds cumulativos sobre o total ~1850 pontos):

| Nível | Nome                  | Pontos mínimos |
|-------|-----------------------|----------------|
| 1     | Iniciante             | 0              |
| 2     | Aprendiz de SELECT    | 100            |
| 3     | Padawan SQL           | 250            |
| 4     | Caçador de JOINs      | 450            |
| 5     | Mestre de Agregações  | 700            |
| 6     | Arquiteto de Queries  | 1000           |
| 7     | Guru do SQL           | 1400           |
| 8     | Lenda do SQL          | 1850           |

"Próximo desafio sugerido" = primeiro desafio (em ordem de pasta) que ainda
não passou.

## 8. Fluxo Git/GitHub

- Repositório é do mentor; o amigo é adicionado como colaborador (push
  access, sem precisar de fork).
- Por desafio: `git checkout -b desafio-01-colunas-e-alias`, edita
  `answer.sql`, roda `pytest challenges/.../test_answer.py -v` local, commit,
  push, abre PR.
- `.github/workflows/tests.yml` roda `pytest` em cada PR (`on: pull_request`)
  e reporta ✅/❌ como check do GitHub — feedback antes mesmo do mentor olhar.
- Mentor revisa o PR (comentários inline, sugestões) e faz merge.
- `docs/workflow-git.md` documenta esse passo a passo para quem nunca usou
  git, incluindo os comandos exatos esperados.

## 9. Escopo de implementação (fases)

Dado que são 100 desafios de conteúdo, a implementação será faseada:

1. **Infraestrutura**: `conftest.py`, `support/runner.py`, os 3 schemas+seeds,
   `scripts/generate_expected.py`, `scripts/progresso.py`, workflow do GitHub
   Actions, templates de desafio, docs de onboarding.
2. **Conteúdo — lote 1**: grupos 1–3 (SELECT básico, WHERE, ORDER BY — 30
   desafios) sobre o domínio `loja`, para validar o motor de testes
   end-to-end com desafios reais.
3. **Conteúdo — lotes seguintes**: grupos 4–10 (70 desafios restantes),
   introduzindo os domínios `escola` e `rede_social` conforme a seção 4.

Cada desafio individual segue sempre o mesmo padrão (README + meta.json +
answer.sql + expected_output.json + test_answer.py gerado a partir do
template), então depois da fase 1 a produção de conteúdo é repetitiva e pode
ser paralelizada/gerada em lote.

## 10. Testes do próprio projeto

- O "motor" (`support/runner.py`, fixtures) tem seus próprios testes
  unitários (não ligados a nenhum desafio específico) garantindo que a
  comparação ordenada/não-ordenada e o diff de erro funcionam corretamente.
- `scripts/progresso.py` e `scripts/generate_expected.py` são verificados
  manualmente (scripts pequenos, uso interno do mentor/aluno) — não
  precisam de suite de testes própria.
