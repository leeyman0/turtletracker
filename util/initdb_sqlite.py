# Hello everybody, production systems don't usually have this
# But it's more convenient to have this so that we can create databases at will
import sqlite3

# Fill in your pathway, but do not commit
# Or else, I will turn you into a turtle with the power of CRISPR gene-editing technology
pathway = "test/test.db"

# Add to this as necessary, but do not take away.
sqlinitscript = """
CREATE TABLE TURTLES (
    TURTLE_ID INTEGER PRIMARY KEY,
    TURTLE_NAME VARCHAR(50)
);

CREATE TABLE TURTLE_SIGHTINGS (
    TURTLE_SIGHTING_ID INTEGER PRIMARY KEY,
    DATE_SUBMITTED INTEGER -- stored as the number of seconds since Unix Epoch
);
    
CREATE TABLE PHOTOS (
    PHOTO_ID INTEGER PRIMARY KEY,
    PHOTO_FILENAME VARCHAR(50),
    PHOTO_EXTENSION VARCHAR(10),
    PHOTO_MIME_TYPE VARCHAR(25),
    PHOTO_DATA BLOB
);

CREATE TABLE TURTLE_SIGHTING_PHOTOS (
    TURTLE_SIGHTING_ID INTEGER,
    PHOTO_ID INTEGER
);
-- And so on...
"""

# actually writing the file
con = sqlite3.connect(pathway)
con.executescript(sqlinitscript)
con.commit()
con.close()