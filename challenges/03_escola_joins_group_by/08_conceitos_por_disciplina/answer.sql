-- escreva sua query aqui
--NESSA EU N TINHA PENSADO NO G.SCORE, BOIEI LEGAL SKKSKSKS
SELECT 
    co.name AS disciplina,
    SUM(CASE WHEN g.score >= 9 THEN 1 ELSE 0 END) AS conceito_a,
    SUM(CASE WHEN g.score >= 7 AND g.score < 9 THEN 1 ELSE 0 END) AS conceito_b,
    SUM(CASE WHEN g.score >= 5 AND g.score < 7 THEN 1 ELSE 0 END) AS conceito_c,
    SUM(CASE WHEN g.score < 5 THEN 1 ELSE 0 END) AS conceito_d,
    COUNT(g.id) AS total_notas                  
FROM courses co

INNER JOIN enrollments e 
    ON e.course_id = co.id
INNER JOIN grades g
    ON g.enrollment_id = e.id

GROUP BY co.name
ORDER BY disciplina
