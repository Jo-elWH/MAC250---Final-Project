# MAC250---Final-Project
MAC250 - RPG Game Database

This database app is based on the basic information needed for an online role-playing game. The entities are Accounts, Guilds, Characters, Zones and Enemies, plus an Enemies_Location junction table that links enemies to the zones they appear in. Each zone gives a race buff to any character standing in it. It is made to run on a local server with a basic front end built in Python.

Features
Displaying, adding and deleting accounts, guilds, characters, zones, enemies and enemy locations in a database running on a local server.
Report pages that show joined information:
Character Zones: each character's race, current zone and the buff that zone gives.
Enemy Locations: which enemies appear in which zones.
Character Guilds: each character and the guild they belong to.
A seed file that fills every table with 10 rows of sample data.
Database Structure
Table	Description
Accounts	Player logins: username, email, password hash
Guilds	Player guilds and their bank gold
Characters	Each character's account, guild, current zone, race, health and attack power
Zones	Game areas, each with a race buff
Enemies	Enemy types with health and attack power
Enemies_Location	Junction table linking Enemies and Zones (many-to-many)
Installation

I used MySQL and Python to build this app. MySQL Workbench and MySQL Server need to be installed, and your local server has to be running. To successfully run this app you will also need to install Flask and mysql-connector-python:

pip install flask mysql-connector-python

The above command can be run in the console.

Next, set up the database by running these two SQL files in MySQL Workbench, in this order:

rpg_schema.sql: creates the rpg_db database and its tables.
rpg_seed.sql: fills the tables with sample data. Running it again resets all tables to the sample data.

You will also have to open the rpg_app.py file in your favourite editor and add your local server's root password on line 27 under DB_CONFIG.

Usage

Once everything is installed and running, double-click the rpg_app.py file (or run python rpg_app.py in the console) and go to this address in your browser: http://127.0.0.1:5000/

Use the links across the top to switch between tables and reports. Each table page has a form for adding a row and a Delete button on every row.

License

This project is licensed under the MIT License. See LICENSE for details.

Author

Joel Hendriks
