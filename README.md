## Setup
To develop this, you need a database.
There are two ways to access one:
1. Install Towson's VPN, sign in to your server every time
2. Use SQLite for local development

The first one doesn't work yet, it will be a task for someone else in the future. The second one works.

## First Time Installation
To run the creation command for the sqlite database, use

```sh
$ python initdb_sqlite.py
```

This will create `test/test.db`, a sqlite database.


Or for non-local installation (which will be the default as we get into it) 

```sh
$ python initdb.py
```

## Running Turtle Tracker
```sh
$ python src/main.py
```

## Recommended Tools
- Python
- TCL/TK and utilities (esp. `wish`)
- For local development: [sqlitebrowser](https://sqlitebrowser.org/)
- For development with VPN: MySQL Workbench version 8


# To-Do List
- [ ] Implement turtle identity adding and 
- [ ] Connect to external Database