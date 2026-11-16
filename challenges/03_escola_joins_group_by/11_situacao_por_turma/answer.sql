-- escreva sua query aqui
WITH situacao_aluno AS(
SELECT 
    s.name AS aluno,
    c.name AS turma,
    co.name AS disciplina,
    ROUND(AVG(g.score),2) AS media,
    SUM(g.absences) AS total_faltas,
    CASE WHEN SUM(g.absences) > 12 THEN 'reprovado_por_falta' 
         WHEN AVG(g.score) >= 6 THEN 'aprovado'
         WHEN AVG(g.score) >= 4 THEN 'recuperacao'
         ELSE 'reprovado' 
    END AS situacao
FROM classes c
    
INNER JOIN students s
    ON s.class_id = c.id
INNER JOIN enrollments e
    ON e.student_id = s.id
INNER JOIN courses co
    ON co.id = e.course_id
INNER JOIN grades g
    ON g.enrollment_id = e.id
    
GROUP BY s.name,c.name,co.name)

SELECT 
    turma,
    SUM(CASE WHEN situacao = 'aprovado' THEN 1 ELSE 0 END) AS aprovado,
    SUM(CASE WHEN situacao = 'recuperacao' THEN 1 ELSE 0 END) AS recuperacao,
    SUM(CASE WHEN situacao = 'reprovado' THEN 1 ELSE 0 END) AS reprovado,
    SUM(CASE WHEN situacao = 'reprovado_por_falta' THEN 1 ELSE 0 END) AS reprovado_por_falta,
    COUNT(*) AS total
FROM situacao_aluno

GROUP BY turma
ORDER BY turma
