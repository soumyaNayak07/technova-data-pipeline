
select 
    "employee_id" as employee_id,
    initcap(trim("employee_name")) as employee_name,
    replace(initcap(trim("city")), 'Bangalore', 'Bengaluru') as city,
    "salary" as salary,
    "joining_date" as joining_date,
    trim("email") as email,
    "department_id" as department_id

from {{ source('technova', 'employees') }}

where 
    "employee_id" is not null
    and "employee_name" is not null
    and "city" is not null
    and "salary" is not null
    and "salary" > 0
    and "joining_date" is not null
    and "joining_date" <= current_date
    and "email" is not null
    and REGEXP_LIKE(
        TRIM("email"),
        '^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$',
        'i'
    )
    and "department_id" is not null
