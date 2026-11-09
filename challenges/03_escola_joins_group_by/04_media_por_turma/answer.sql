-- escreva sua query aqui
SELECT
    c.name AS turma,
    c.shift AS turno,
    COUNT(DISTINCT(e.student_id)) AS qtd_alunos,
    ROUND(AVG(g.score),2) AS media_geral
FROM classes AS c

INNER JOIN students s
    ON s.class_id = c.id  

INNER JOIN enrollments e
    ON e.student_id = s.id

INNER JOIN grades g
    ON g.enrollment_id = e.id

GROUP BY c.name, c.shift
ORDER BY media_geral DESC
