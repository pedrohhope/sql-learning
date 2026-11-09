-- escreva sua query aqui
SELECT
    s.name AS aluno,
    c.name AS turma,
    co.name AS disciplina,
    ROUND(AVG(g.score),2) AS media
FROM enrollments e

INNER JOIN students s 
    ON s.id = e.student_id
INNER JOIN classes c
    ON c.id = s.class_id
INNER JOIN courses co
    ON co.id = e.course_id
INNER JOIN grades g
    ON g.enrollment_id = e.id

GROUP BY s.name,c.name,co.name
HAVING AVG(g.score) < 6 
ORDER BY aluno
