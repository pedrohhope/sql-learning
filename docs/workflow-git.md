# Fluxo de trabalho com Git

Para cada desafio que você for resolver:

1. Atualize sua branch principal:

   ```bash
   git checkout master
   git pull
   ```

2. Crie uma branch nova com o nome do desafio:

   ```bash
   git checkout -b desafio-01-select-tudo
   ```

3. Edite o `answer.sql` do desafio.

4. Rode o teste localmente até passar:

   ```bash
   pytest challenges/01_select_basico/01_select_tudo -v
   ```

5. Adicione e comite sua mudança:

   ```bash
   git add challenges/01_select_basico/01_select_tudo/answer.sql
   git commit -m "resolve desafio 01 - select tudo"
   ```

6. Suba sua branch:

   ```bash
   git push -u origin desafio-01-select-tudo
   ```

7. Abra um Pull Request no GitHub da sua branch para a `master`. O GitHub
   Actions vai rodar os testes automaticamente e mostrar ✅ ou ❌ no PR.
   Atenção: essa verificação roda a suíte **inteira**, com todos os desafios do
   repositório — então é normal ver ❌ enquanto os outros desafios ainda não
   foram resolvidos, mesmo que a sua resposta esteja correta. Em vez de olhar a
   cor da verificação, abra o log do Actions e procure a linha do teste do seu
   desafio (por exemplo
   `challenges/01_select_basico/01_select_tudo/test_answer.py`).

8. Aguarde a revisão. Se pedirem ajustes, edite o `answer.sql` de novo, comite
   e suba (`git push`) na mesma branch — o PR atualiza automaticamente.
