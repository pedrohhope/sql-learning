select
p.name as produto,
p.price*p.stock as valor_em_estoque
from products as p;