-- escreva sua query aqui
SELECT
    c.name AS turma,
    ROUND(AVG(CASE WHEN co.name = 'Matemática' THEN g.score END), 2) AS matematica,
    ROUND(AVG(CASE WHEN co.name = 'Física' THEN g.score END), 2) AS fisica,
    ROUND(AVG(CASE WHEN co.name = 'Português' THEN g.score END), 2) AS portugues,
    ROUND(AVG(CASE WHEN co.name = 'Inglês' THEN g.score END), 2) AS ingles,
    ROUND(AVG(CASE WHEN co.name = 'História' THEN g.score END), 2) AS historia,
    ROUND(AVG(CASE WHEN co.name = 'Geografia' THEN g.score END), 2) AS geografia,
    ROUND(AVG(CASE WHEN co.name = 'Química' THEN g.score END), 2) AS quimica
FROM students s

INNER JOIN classes c
    ON c.id = s.class_id
INNER JOIN enrollments e
    ON e.student_id = s.id
INNER JOIN courses co
    ON co.id = e.course_id
INNER JOIN grades g
    ON g.enrollment_id = e.id

GROUP BY c.name
ORDER BY c.name
