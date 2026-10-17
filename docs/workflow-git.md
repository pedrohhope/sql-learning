# Fluxo de trabalho com Git

Para cada desafio que você for resolver:

1. Atualize sua branch principal:

   ```bash
   git checkout main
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

7. Abra um Pull Request no GitHub da sua branch para a `main`. O GitHub
   Actions vai rodar os testes automaticamente e mostrar ✅ ou ❌ no PR.
   Essa verificação roda só os testes dos desafios cujo `answer.sql` você
   alterou no PR — então o ❌ ou ✅ já reflete diretamente a sua resposta,
   sem ruído dos desafios que você ainda não resolveu. (Se o PR mexer em
   algo além de `answer.sql`, como `conftest.py` ou os arquivos em
   `support/`, a suíte completa roda como rede de segurança.)

8. Aguarde a revisão. Se pedirem ajustes, edite o `answer.sql` de novo, comite
   e suba (`git push`) na mesma branch — o PR atualiza automaticamente.
