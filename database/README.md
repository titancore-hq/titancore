# Application database

The application supports PostgreSQL exclusively. Models extend
`titancore.database.Model` and use SQLAlchemy mapped columns. The application
registers `DatabaseServiceProvider` explicitly; `DATABASE_URL` selects the
connection. PostgreSQL requires pgvector for framework database sessions.

`migrations/versions/0001_create_users.py` is a standard Alembic revision.
Alembic owns migration execution and transactions. The integration test applies
and reverses the actual revision against an isolated PostgreSQL schema.

No console migration catalog, factories, or seeder runtime is supplied by the
pinned framework. Do not import or document unavailable convenience APIs.
