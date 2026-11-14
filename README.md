## Setup
To develop this, you need a database.
There are two ways to access one:
1. Install Towson's VPN, sign in to your server every time
2. Use SQLite for local development

The first one doesn't work yet, it will be a task for someone else in the future. The second one works.

## First Time Installation
You need Python 3, and you need the MySQL connector, which you can install with:

```sh
$ pip install --user mysql-connector-python
```

You will also need Towson's famed prize-winning VPN connection secret recipe.

## Running Turtle Tracker
```sh
$ python src/main.py
```

## Recommended Tools
- Python
- TCL/TK and utilities (esp. `wish`)
- For development with VPN: MySQL Workbench version 8


# To-Do List
- [ ] Implement turtle identity adding and 
- [ ] Connect to external Database