-- escreva sua query aqui
SELECT 
    co.name disciplina,
    ROUND(AVG(CASE WHEN term = 1 THEN g.score END),2) AS media_b1,
    ROUND(AVG(CASE WHEN term = 3 THEN g.score END),2) AS media_b3,
    ROUND(AVG(CASE WHEN term = 3 THEN g.score END) - AVG(CASE WHEN term = 1 THEN g.score END), 2) AS evolucao
FROM enrollments e

INNER JOIN courses co
    ON co.id = e.course_id
INNER JOIN grades g
    ON g.enrollment_id = e.id
    
GROUP BY co.name
ORDER BY evolucao DESC
