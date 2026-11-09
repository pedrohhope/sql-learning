-- escreva sua query aqui
SELECT 
    c.name AS turma,
    s.name AS aluno,
    MAX(CASE WHEN g.term = 1 THEN g.score END) AS b1,
    MAX(CASE WHEN g.term = 2 THEN g.score END) AS b2,
    MAX(CASE WHEN g.term = 3 THEN g.score END) AS b3,
    MAX(CASE WHEN g.term = 4 THEN g.score END) AS b4,
    ROUND(AVG(g.score),2) AS media
FROM students s
    
INNER JOIN classes c
    ON c.id = s.class_id 
INNER JOIN enrollments e
    ON e.student_id = s.id
INNER JOIN grades g
    ON g.enrollment_id = e.id
INNER JOIN courses co
    ON co.id = e.course_id

WHERE co.name = 'Matemática'
GROUP BY c.name,s.name
ORDER BY c.name,s.name
