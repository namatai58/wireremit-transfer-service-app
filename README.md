# wireremit-transfer-service-app
GTPractical: [Namatai Kwashira]


# Focus and General Information 
The focus was on task 1 (Databases) and API because of my data background and I have been working tirelessly to 
improve my  software development skills particulary backend. 

The tests use a temporary SQLite database. GitHub Actions runs them on every push.

## Known limitations
- There is no login, so anyone who can reach the API can view or cancel any transfer.
- Repeating a create request makes a second transfer.
- Tests run on SQLite, not PostgreSQL.
- No endpoint marks a transfer as PAID or FAILED.

## What I would do next

- Add login and let customers see only their own transfers.
- Add a `PROCESSING` status before connecting a payment provider.


## To run this app 
 - Git, Docker Desktop (running) and internet for the first run. Then:
 - git clone https://github.com/namatai58/wireremit-transfer-service-app.git
 - cd wireremit-transfer-service-app
 - cp .env.example .env
 - docker compose up --build -d
 - then open : http://localhost:8000


## To run the queries in terminal:

docker compose cp queries.sql db:/tmp/queries.sql
docker compose exec db psql -U wiremit -d wiremit -f /tmp/queries.sql


## Tests

Install [uv](https://docs.astral.sh/uv/), then run in terminal:

uv sync
uv run pytest