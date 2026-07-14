select
    (payload->>'order_id')::text as order_id,
    (payload->>'customer_id')::text as customer_id,
    (payload->>'customer_name')::text as customer_name,
    (payload->>'product_id')::text as product_id,
    (payload->>'product_name')::text as product_name,
    (payload->>'quantity')::int as quantity,
    (payload->>'unit_price')::numeric as unit_price,
    (payload->>'quantity')::int * (payload->>'unit_price')::numeric as revenue,
    (payload->>'order_ts')::timestamp as order_ts
from raw.orders
