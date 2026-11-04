-- escreva sua query aqui
SELECT
    t.name AS professor,
    t.department AS departamento,
    COUNT(DISTINCT(co.id)) AS qtd_disciplinas,
    COUNT(DISTINCT(e.student_id)) AS qtd_alunos,
    COUNT(e.student_id) AS total_matriculas
FROM teachers t

INNER JOIN courses co
    ON co.teacher_id = t.id

INNER JOIN enrollments e
    ON e.course_id = co.id

GROUP BY t.name
ORDER BY t.id
