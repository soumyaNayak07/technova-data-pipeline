select * 
from {{ ref('stg_employees') }}
where email is null or
NOT REGEXP_LIKE(
    TRIM(email),
    '^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$',
    'i'
)