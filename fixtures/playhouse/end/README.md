# The playhouse

Season tickets at the playhouse: a subscriber renews and pays by card.

You need Python 3.14 and uv 0.13.9.

Install what is pinned:

```sh
uv sync --frozen
```

Run every check and the tests:

```sh
sh check.sh
```

Start the product. It answers at http://127.0.0.1:8201; a subscriber opens
`/ticket/CODE`, the code of their row in the office's sheet.

```sh
uv run python -m playhouse
```

The office's two files are loaded with the product stopped, by
`uv run python -m playhouse.load TICKETS PEOPLE`, and PayRight is reached through the
settings `PAYRIGHT_ADDRESS` and `PAYRIGHT_SECRET_KEY`.
