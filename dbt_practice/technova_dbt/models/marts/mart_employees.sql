select 
e.employee_id as employee_id,
e.employee_name as employee_name,
e.city as city,
e.salary as salary,
e.joining_date as joining_date,
e.email as email,
d.department_name as department_name,
d.manager_name as manager_name

from {{ ref('stg_employees') }} as e
join {{ ref('stg_departments') }} as d
on e.department_id = d.department_id