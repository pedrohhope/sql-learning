# CLAUDE.md — sql-learning

Plataforma de desafios de SQL corrigidos por pytest, para ensinar SQL **e** o
fluxo Git/GitHub (branch → PR → review). O aluno só edita `answer.sql`; o mentor
cria os desafios. Spec original: `docs/superpowers/specs/2026-10-17-sql-learning-platform-design.md`.

## Regras gerais

- Todo texto voltado ao aluno (README, enunciados, mensagens de erro, docstrings)
  é em **português do Brasil**. Nomes de tabelas/colunas do banco são em inglês.
- Arquivos em UTF-8; JSON com `ensure_ascii=False` e `indent=2`.
- Não quebre o que já existe: **não altere módulos já publicados** (em especial
  `challenges/01_select_basico/`) nem os `answer.sql` do aluno.
- Não altere `seed.sql` de um domínio existente — isso muda o resultado de todos
  os desafios daquele banco. Precisa de mais dados? Crie um domínio novo ou só
  *adicione* tabelas novas (sem mudar linhas existentes).
- Toda mudança termina com `pytest` rodando. Desafios ainda não resolvidos
  falham com o `answer.sql` placeholder — isso é esperado; o resto deve passar.

## Estrutura

```
challenges/<módulo>/<NN>_<nome>/   # um desafio
  README.md  meta.json  answer.sql  expected_output.json  test_answer.py
data/<domínio>/schema.sql, seed.sql  # bancos SQLite montados em memória
solutions/<módulo>/<NN>_<nome>.sql   # gabaritos do mentor (git-ignored, NUNCA commitar)
support/runner.py                    # run_query + assert_same_result
scripts/                             # run_query.py, generate_expected.py, progresso.py
scripts/painel.py + painel.html      # painel no navegador (stdlib, só 127.0.0.1)
tests/                               # testes do próprio projeto
```

## Painel no navegador

- `scripts/painel.py` só usa a biblioteca padrão, escuta só em `127.0.0.1` e só
  grava `answer.sql` quando a query está **certa**. Commit e push ficam com o
  aluno (é o treino de Git) — o painel apenas mostra os comandos.
- Cada execução roda numa cópia nova do banco (`backup` de um template em
  memória), com limite de tempo. A lógica fica na classe `Painel`, testada em
  `tests/test_painel.py`; o HTML é um arquivo único, sem dependências além das fontes.
- Preferências do painel (tema: `escuro`, o padrão, ou `claro`) ficam em
  `.painel.json` na raiz, gravado pelo servidor e fora do git.
- "Caminho dos dados": `scripts/caminho.py` quebra a query nas etapas lógicas
  (heurística por cláusulas de nível superior, sem parser completo) e o painel
  conta as linhas de cada etapa. Formas não suportadas (UNION, SELECT sem FROM)
  mostram só o resultado. Todo gabarito novo deve rodar em todas as etapas sem
  erro — confira ao criar desafios.
- Desafio novo aparece no painel automaticamente (lê `challenges/*/*/meta.json`
  e o título da 1ª linha do README: `# Desafio NN — Título`).

## Padrão de nomes

- **Módulo:** `NN_<domínio>_<tema>` — número sequencial, o "lugar" (banco em
  `data/`) e o tema. Ex.: `03_escola_joins_group_by`. O próximo módulo usa o
  próximo número livre.
  - **Um módulo = um domínio.** Cada módulo novo deve explorar um lugar/tema
    diferente para dar variedade (loja, escola, rede_social, ...). Se uma leva
    tem desafios de dois bancos, vira dois módulos (números consecutivos).
  - `01_select_basico` é legado (antes do padrão) e fica como está — está em
    `LEGACY_MODULES` em `tests/test_challenges_structure.py`.
- **Desafio:** `NN_nome_em_snake_case` (sem acentos), numerado a partir de `01`
  **dentro de cada módulo**. Nome curto e descritivo do que a query entrega
  (`media_por_turma`, `melhor_aluno_por_turma`), sem jargão como "matriz_x_y".
- **Domínio:** pasta em `data/` em snake_case; fixture correspondente
  `<domínio>_db` em `conftest.py`. Domínios atuais: `loja`, `escola`, `streaming`,
  `eventos`, `logistica`, `varejo`, `saas`.
- O teste `test_folder_names_follow_convention` valida tudo isso.

## Arquivos de cada desafio

- `meta.json`: `{"topic": "<módulo sem a data>", "difficulty": ..., "points": ..., "domain": ...}`
  - `topic` = nome do módulo sem o número (ex.: `escola_joins_group_by`).
  - Pontos por dificuldade: `facil=10`, `medio=20`, `dificil=30`, `misto=40`.
- `answer.sql`: sempre começa só com `-- escreva sua query aqui`.
- `test_answer.py`: template fixo (copie de um desafio existente); muda só o
  fixture (`<domínio>_db`) e `ordered=True/False`.
- `expected_output.json`: **sempre gerado** rodando o gabarito, nunca escrito à mão:
  `python scripts/generate_expected.py solutions/<módulo>/<desafio>.sql --domain <d> --out challenges/<módulo>/<desafio>/expected_output.json`
- `README.md` do desafio:
  ```
  # Desafio NN — Título

  Enunciado. Tabela markdown | coluna | conteúdo | com os nomes EXATOS das colunas.

  **A ordem das linhas importa** neste desafio.   ← só se ordered=True

  **Tabelas:** `t1`, `t2`

  **Dica:** uma dica que ensine o conceito, sem entregar a query.
  ```

## Como escrever bons desafios

- Diga o nome exato de cada coluna do resultado e o critério de ordenação.
- Valores fracionários: exija `ROUND(..., 2)` no enunciado (a comparação é exata).
  Diga se comparações/subtrações usam o valor arredondado ou não.
- Use `ordered=True` só quando o enunciado pede `ORDER BY`, e garanta que não há
  empate na chave de ordenação (senão o teste fica ambíguo).
- O resultado esperado não pode ser trivial: queries com erros típicos
  (`COUNT(*)` em vez de `COUNT(DISTINCT)`, `INNER` em vez de `LEFT JOIN`,
  `ELSE 0` onde deveria ser `NULL`) devem dar resultado diferente. Teste isso.
- Dificuldade progride dentro do módulo (médio → difícil).
- Desafio que referencia outro cita pelo título, não pelo número.

## Trilha de engenharia de dados (módulos 04–08)

O aluno estuda engenharia de dados. Módulos novos devem priorizar o que a área usa
de verdade: window functions, CTEs, sessionização, qualidade de dados,
modelagem dimensional (fato/dimensão, SCD), métricas de produto, carga
incremental. Ideias ainda não cobertas: carga incremental/upsert (exige o runner
aceitar DML e conferir o estado da tabela depois), JSON/semi-estruturado, pivot e
unpivot, otimização/índices.

Dados de um domínio devem conter **de propósito** os casos que diferenciam a
resposta certa de um erro típico (duplicata mais antiga que o "original",
cliente que cancela e volta, dia sem eventos, venda no dia exato da troca de
preço...). Se um erro típico dá o mesmo resultado que o gabarito, ajuste os dados.

## Checklist ao criar um módulo

1. Escolha domínio + tema que ainda não foram explorados juntos.
2. Escreva os gabaritos em `solutions/<módulo>/`.
3. Gere `expected_output.json`, crie README, meta, answer placeholder e test.
4. Se criou domínio novo: `data/<d>/schema.sql` + `seed.sql`, fixture em
   `conftest.py` e contagem de linhas em `tests/test_fixtures.py`.
5. Atualize a tabela de módulos no `README.md` da raiz.
6. Rode `pytest` — `tests/test_solutions.py` confere todos os gabaritos.
7. Confira determinismo: com os dados inseridos em ordem invertida, o gabarito
   deve dar o mesmo resultado (se não, há empate na ordenação ou no `ROW_NUMBER`).
