-- escreva sua query aqui
SELECT
    co.name AS disciplina,
    t.name AS professor,
    COUNT(DISTINCT(e.student_id)) AS qtd_alunos,
    ROUND(AVG(g.score),2) AS media
FROM classes c

INNER JOIN courses co
    ON co.id = e.course_id

INNER JOIN teachers t
    ON t.id = co.teacher_id

INNER JOIN students s
    ON c.id = s.class_id

INNER JOIN grades g
    ON g.enrollment_id = e.id

INNER JOIN enrollments e
    ON e.course_id = co.id

GROUP BY co.name
ORDER BY co.id
