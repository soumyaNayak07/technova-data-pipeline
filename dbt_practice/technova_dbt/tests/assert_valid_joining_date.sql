select joining_date
from {{ ref('stg_employees') }}
where joining_date is null or
joining_date > current_date