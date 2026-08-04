# Real-Time Sales Analytics Pipeline

![Python](https://img.shields.io/badge/python-3.12-blue)
![Docker](https://img.shields.io/badge/docker-compose-2496ED?logo=docker&logoColor=white)
![Airflow](https://img.shields.io/badge/orchestration-Airflow-017CEE?logo=apacheairflow&logoColor=white)
![dbt](https://img.shields.io/badge/transform-dbt-FF694B?logo=dbt&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

A simulated e-commerce data stack: Kafka ingestion → Airflow orchestration → dbt transforms → Streamlit dashboard.

## What each piece does (plain English)

| Piece | Think of it as... | What it does here |
|---|---|---|
| **producer** | A cashier who never stops | Makes up fake orders and shouts them into Kafka every 1-3 seconds |
| **Kafka** | A mailroom with labeled bins | Holds incoming order messages until someone picks them up |
| **consumer** | The mail clerk | Empties the Kafka bin and writes each order into Postgres, raw |
| **Postgres** | A filing cabinet | Stores raw orders, then dbt's cleaned-up tables |
| **Airflow** | An alarm clock + supervisor | Every 10 min: wakes the clerk (consumer), then tells dbt to tidy up |
| **dbt** | An editor | Turns messy raw JSON into clean tables: `stg_orders` → `daily_sales_summary` |
| **Streamlit** | The shop window | Shows charts of revenue, top products, orders — reading dbt's clean table |

## Run it

```bash
cd Real-Time-Sales-Analytics-Pipeline
cp .env.example .env   # first time only — sets db credentials
docker compose up --build
```

Wait ~1-2 minutes for everything to start, then:

1. **Airflow UI**: http://localhost:8081 (user `admin`, password is printed in the airflow container logs — run `docker compose logs airflow | grep password`)
2. In Airflow, un-pause and trigger the `sales_pipeline` DAG (or wait 10 min for its schedule)
3. **Dashboard**: http://localhost:8501 — refresh after the DAG finishes

## Check things manually (optional)

```bash
# see raw orders landing
docker exec -it sales-pipeline-postgres-1 psql -U sales -d salesdb -c "select count(*) from raw.orders;"

# see the clean mart table after a DAG run
docker exec -it sales-pipeline-postgres-1 psql -U sales -d salesdb -c "select * from analytics.daily_sales_summary limit 5;"
```

## Project structure

```text
Real-Time-Sales-Analytics-Pipeline/
├── airflow/
│   └── dags/
│       └── sales_pipeline_dag.py       # DAG: run consumer, then trigger dbt
├── producer/                           # fake order generator -> Kafka
│   ├── producer.py
│   ├── Dockerfile
│   └── requirements.txt
├── consumer/                           # Kafka -> raw Postgres table
│   └── consumer.py
├── dbt/                                # staging + mart SQL models, tests
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── models/
│       ├── staging/
│       │   ├── stg_orders.sql
│       │   └── schema.yml
│       └── marts/
│           └── daily_sales_summary.sql
├── dashboard/                          # Streamlit app
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── screenshots/                        # used in this README
│   ├── airflow-success.jpg
│   └── dashboard.jpg
├── docker-compose.yml                  # wires all services together
├── init.sql                            # creates raw.orders table on first boot
├── .env.example                        # environment variable template
├── .gitignore
├── LICENSE
└── README.md
```

## Screenshots

**Airflow DAG run:**

![Airflow success](screenshots/airflow-success.jpg)

**Dashboard:**

![Dashboard](screenshots/dashboard.jpg)

## Next steps to extend it

- Add a second Kafka topic (`clicks`) and a matching staging model
- Add more dbt tests (`accepted_values`, custom SQL tests)
- Swap Streamlit for Power BI/Metabase if you prefer
- Deploy the dashboard alone to Streamlit Community Cloud with a hosted Postgres (e.g. Supabase) for a live resume link
- Move the remaining hardcoded db credentials in `consumer/consumer.py` and `dashboard/app.py` to environment variables, matching `docker-compose.yml`

## License

Abhishek Gunagi — see [LICENSE](LICENSE).