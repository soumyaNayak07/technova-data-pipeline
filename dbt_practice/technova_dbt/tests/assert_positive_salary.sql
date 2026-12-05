select * 
from {{ ref('stg_employees') }}
where salary <= 0 and
salary is not null