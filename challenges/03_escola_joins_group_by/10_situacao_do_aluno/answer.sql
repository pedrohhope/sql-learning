-- escreva sua query aqui
SELECT 
    s.name AS aluno,
    c.name AS turma,
    co.name AS disciplina,
    ROUND(AVG(g.score),2) AS media,
    SUM(g.absences) AS total_faltas,
    CASE WHEN SUM(g.absences) > 12 THEN 'reprovado por falta' 
         WHEN AVG(g.score) >= 6 THEN 'aprovado'
         WHEN AVG(g.score) >= 4 THEN 'recuperacao'
         ELSE 'reprovado' 
    END
    AS situacao
FROM classes c
    
INNER JOIN students s
    ON s.class_id = c.id
INNER JOIN enrollments e
    ON e.student_id = s.id
INNER JOIN courses co
    ON co.id = e.course_id
INNER JOIN grades g
    ON g.enrollment_id = e.id
    
GROUP BY s.name,c.name,co.name
ORDER BY s.name,c.name,co.name
