-- escreva sua query aqui
SELECT
    c.name AS turma,
    co.name AS disciplina,
    COUNT(e.id) AS qtd_matriculas
FROM classes c    

CROSS JOIN courses co
LEFT JOIN students s
    ON s.class_id = c.id
LEFT JOIN enrollments e
    ON e.student_id = s.id AND e.course_id = co.id

GROUP BY c.name,co.name
ORDER BY c.name,co.name
