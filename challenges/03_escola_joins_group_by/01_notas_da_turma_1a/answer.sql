-- escreva sua query aqui
SELECT
    s.name AS aluno,
    co.name AS disciplina,
    t.name AS professor,
    g.score AS nota
FROM classes AS c

INNER JOIN students s
    ON c.id = s.class_id

INNER JOIN enrollments e
    ON e.student_id = s.id

INNER JOIN courses co
    ON e.course_id = co.id

INNER JOIN teachers t
    ON t.id = co.teacher_id

INNER JOIN grades g
    ON e.id = g.enrollment_id


WHERE g.term = 1 AND c.name = '1A' 
ORDER BY s.name, co.name;
