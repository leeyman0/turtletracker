# First Time Installation
You need Python 3, and you need the MySQL connector, which you can install with:

```bash
pip install --user mysql-connector-python tkcalendar pillow
```

## What are we installing with PIP?

* MySQL Connector, for obvious reasons.
* tkcalendar, for the tkinter GUI date input.
* Pillow, to display jpeg images in tkinter.

# Network

If you're not on TU's universtion network, you will also need Towson's famed prize-winning VPN connection secret recipe (https://vpnc.towson.edu). Alternatively, you can run this on a TU Virtual Workspace (https://vw.towson.edu).

## Running Turtle Tracker

```bash
python src/main.py
```

## Recommended Tools
- Python
- TCL/TK and utilities (esp. `wish`)
- For development with VPN: MySQL Workbench version 8


# To-Do List
- [ ] Implement turtle identity adding and 
- [x] Connect to external Database