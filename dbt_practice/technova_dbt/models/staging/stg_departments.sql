select 
    "department_id" as department_id,
    initcap(trim("department_name")) as department_name,
    initcap(trim("manager_name")) as manager_name

from {{ source('technova', 'departments') }}

where
    "department_id" is not null
    and "department_name" is not null
    and "manager_name" is not null