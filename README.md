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

## Resolver pelo navegador (painel)

```bash
python scripts/painel.py
```

Abre `http://127.0.0.1:8765` com a lista de todos os desafios (os concluídos
ficam marcados com ✓), o enunciado, as tabelas do banco e um editor. Escreva a
query, aperte **Ctrl + Enter** e o painel mostra o seu resultado lado a lado com
o esperado, marcando as linhas que sobram ou faltam. Quando estiver certa, o
botão **Salvar no answer.sql** grava a resposta no arquivo do desafio e mostra os
comandos de git para você fazer o commit e o push — essa parte continua sendo sua.

Depois de rodar, a aba **Caminho dos dados** mostra a query na ordem em que o
banco executa (CTEs → FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT →
ORDER BY → LIMIT), com quantas linhas existem depois de cada etapa e o que mudou
("+30 pela junção", "−12 filtradas", "500 linhas viraram 7 grupos"). Clique numa
etapa para ver as linhas daquele ponto. Ótimo para entender por que um JOIN
multiplica linhas ou por que o filtro deveria estar no `HAVING`.

Na primeira vez que o painel abre, um tour curto apresenta a plataforma usando o
desafio 01 do módulo 01. O passo em que você parou fica salvo no navegador (se recarregar,
ele continua de onde estava). Até chegar ao último passo, o tour volta sempre que o painel abre; fechar no × só pausa. Dá para clicar e digitar na parte destacada. O botão **Tour** no topo retoma ou mostra tudo de novo.

Quando a query certa já é a que está no `answer.sql`, o painel não pede para salvar de
novo: mostra direto os comandos de git.

A aba **Desempenho** compara a sua query com o gabarito em um gráfico: tempo
(mediana de algumas execuções) e trabalho do SQLite (instruções executadas, um
número que não depende do computador). É só informativo — não conta para acertar.
Sem a pasta `solutions/`, as instruções do gabarito vêm de
`data/desempenho_gabarito.json` e o tempo dele é estimado na mesma proporção.

O painel só usa a biblioteca padrão do Python e só aceita conexões da sua própria
máquina. Para parar, `Ctrl + C` no terminal.

## Como resolver um desafio (pelo terminal)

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

## Referência e ferramentas

- **[docs/referencia-sql.md](docs/referencia-sql.md)**: um exemplo curto de cada recurso
  usado nos desafios (JOINs, GROUP BY, CASE, datas, CTEs, window functions, padrões de
  engenharia de dados...), com os erros mais comuns e links para o tutorial do W3Schools (ou a documentação do
  SQLite, quando o W3Schools não cobre o assunto).
  Cada enunciado termina com uma seção **Para consultar** apontando para o que importa
  naquele desafio. No painel, o botão **Referência SQL** abre tudo sem sair da tela;
  clicar em "exemplos na referência" num enunciado abre só aquele trecho, com um botão
  para voltar ao desafio. Links de documentação (W3Schools, sqlite.org, Wikipedia, Kimball)
  abrem numa webview dentro do painel — precisa de internet; o botão **Abrir no
  navegador** fica sempre à mão. Dentro da webview, ‹ e › (ou Alt + ← / Alt + →) voltam e
  avançam entre as páginas visitadas.
  No enunciado, o bloco **Para consultar** já vem aberto e a **Dica** vem fechada (clique
  para ver), as duas abaixo das tabelas do banco.
- **[DB Browser for SQLite](https://sqlitebrowser.org/)**: programa gratuito para abrir e
  explorar um banco SQLite com interface gráfica.
- **[sqlite3](https://www.sqlite.org/cli.html)**: o terminal oficial do SQLite.
- **[Documentação do SQLite](https://www.sqlite.org/lang.html)**: a referência completa.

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
- **`streaming`** — app de música: `users`, `artists`, `tracks`, `plays` (cada reprodução).
- **`eventos`** — log de eventos de um app de compras: `app_users`, `events`
  (`app_open` → `view_product` → `add_to_cart` → `checkout` → `purchase`).
- **`logistica`** — clientes, pedidos e entregas **com dados sujos de propósito**
  (duplicatas, nulos, textos e datas inconsistentes).
- **`varejo`** — data warehouse em esquema estrela: `fact_sales` + `dim_date`,
  `dim_store`, `dim_product` (SCD tipo 2) e a staging `stg_sales`.
- **`saas`** — empresa de assinatura: `customers`, `subscriptions` (plano e MRR),
  `payments` e o calendário `months`.

## Módulos

Cada módulo usa um "lugar" (banco de dados) e um tema, no padrão
`NN_<banco>_<tema>`.

| Módulo | Banco | Assunto | Desafios |
|---|---|---|---|
| `01_select_basico` | loja | SELECT, alias, DISTINCT, LIMIT | 10 (fácil) |
| `02_loja_joins_group_by` | loja | JOIN de várias tabelas, GROUP BY/HAVING, matriz cidade × status | 3 (médio/difícil) |
| `03_escola_joins_group_by` | escola | JOINs de até 6 tabelas, HAVING, matrizes (pivô com `CASE WHEN`), `CROSS JOIN` | 13 (médio/difícil) |
| `04_streaming_window_functions` | streaming | `ROW_NUMBER`, `RANK`/`DENSE_RANK`, top N por grupo, acumulado, média móvel, `LAG`, `NTILE` | 9 (médio/difícil) |
| `05_eventos_ctes_e_sessoes` | eventos | CTEs encadeadas, funil de conversão, sessionização, *gaps and islands*, CTE recursiva | 9 (médio/difícil) |
| `06_logistica_qualidade_de_dados` | logistica | perfil de nulos, deduplicação, padronização de texto/datas, órfãos, relatório de qualidade | 8 (médio/difícil) |
| `07_varejo_modelagem_dimensional` | varejo | esquema estrela, dimensão de datas, SCD tipo 2, lookup de chave substituta | 8 (médio/difícil) |
| `08_saas_metricas` | saas | MRR, crescimento, churn, retenção por coorte, ARPU, quartis, upgrades | 9 (médio/difícil) |

Os módulos 04 a 08 formam a trilha de **engenharia de dados**: são os padrões de SQL
que mais aparecem em pipelines, data warehouses e entrevistas da área.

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
