select
    date_trunc('day', order_ts) as order_date,
    product_name,
    sum(quantity) as units_sold,
    sum(revenue) as total_revenue,
    count(distinct order_id) as num_orders
from {{ ref('stg_orders') }}
group by 1, 2
order by 1 desc
