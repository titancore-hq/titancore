# Application Database example

The pinned Titancore revision includes Database, Alembic, and `aiosqlite` in
the standard framework installation. Foundation registers its Database
provider, and the native Console includes migration and seeding commands.
Application-owned configuration is in `config/database.py`; by default it
uses `database/titancore.sqlite` beneath the application root. Set
`DB_DATABASE` to select a different path.

The example User model and factory defaults are in `app/models/user.py`. The
initial users-table revision is in `database/migrations/versions/`, and
`database/seeders/database_seeder.py` contains the repeatable local seeder.
The framework owns the model, migration, factory, and seeder runtime.

From the repository root, apply the migration and insert the sample user with:

```sh
make console ARGS="migrate"
make console ARGS="db:seed --force"
make console ARGS="db:show --counts"
```

The integration test uses a temporary SQLite file, applies the checked-in
revision, exercises model persistence, factory creation, seeder discovery and
native database assertions, then verifies the native test transaction rolls
back its rows.
