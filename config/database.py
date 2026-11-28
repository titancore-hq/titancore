"""Configure the native Database component with local SQLite defaults.

The relative database file is resolved beneath the Titanspan application root.
"""

from titanspan.support import env

config = {
    "default": env("DB_CONNECTION", "sqlite"),
    "connections": {
        "sqlite": {
            "driver": "sqlite",
            "database": env("DB_DATABASE", "database/titanspan.sqlite"),
        },
    },
}
