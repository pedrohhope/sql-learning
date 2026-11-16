-- escreva sua query aqui
WITH media AS(
    SELECT
        c.name AS turma,
        s.name AS aluno,
        AVG(g.score) AS mediag
    FROM enrollments e
    
    INNER JOIN students s 
        ON s.id = e.student_id
    INNER JOIN grades g
        ON g.enrollment_id = e.id
    INNER JOIN classes c
        ON s.class_id = c.id
    
    GROUP BY s.name)

SELECT
    turma,
    aluno,
    ROUND(MAX(mediag),2) AS media_geral
FROM media
   
GROUP BY turma
ORDER BY turma
