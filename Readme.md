Swastik Library - Weather Signup
A small Tkinter desktop app that lets a user enter signup details and fetches the current weather for the entered city using WeatherAPI, saving both the form data and weather into a MySQL table named student.

Features
Clean two‑panel Tkinter UI (signup form + live weather).

Fetches weather (°C, °F, condition) for a given city.

Persists signup details and weather into MySQL (library_db.student).

Tech stack
Python 3.x

Tkinter (GUI)

requests (HTTP)

mysql‑connector‑python (MySQL client)

MySQL 8.x server

Project structure
interface.py — main GUI application.

connect.py — minimal example connecting to a sample database.

whetherapi.py — simple CLI weather fetch sample.

student_database.sql — SQL to create and evolve the student table.

Prerequisites
Python 3.9+ installed.

MySQL Server running locally.

A WeatherAPI key (https://www.weatherapi.com/).

Python packages:

requests

mysql-connector-python

python-dotenv (optional if using environment variables)

Install packages:
pip install -r requirements.txt

Example requirements.txt:
requests
mysql-connector-python
python-dotenv

Database setup
Create database and table

Open MySQL client and run student_database.sql to create the library_db database and the student table with extra weather columns:

Columns: id, fn, ln, prg, email, dpt, cit_nm, phone, created_at, temp_c, temp_f, condition_txt

Verify permissions

Ensure the MySQL user configured in the app can SELECT/INSERT/UPDATE on library_db.student.

Configuration
Never commit real secrets. Use environment variables or a local .env file ignored by Git.

Create a .env (not committed) with:
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=library_db
WEATHER_API_KEY=your_weatherapi_key

Also include a .env.example in the repo with placeholder values.

Run the app
python interface.py

Fill the form (First name and Email required).

Enter a city (e.g., London).

Click “Submit & Get Weather” to fetch weather and save to MySQL.

Notes and tips
If weather fields show NULL in the table, ensure the INSERT in interface.py includes temp_c, temp_f, and condition_txt, which this version does.

Network errors are handled with basic messages in the status area.

Use the Clear button to reset the form quickly.

Troubleshooting
MySQL connection errors:

Check DB_HOST, DB_USER, DB_PASSWORD, DB_NAME in the environment.

Ensure MySQL is running and reachable on the configured host/port.

Weather errors:

Confirm WEATHER_API_KEY is set and valid.

Check for internet connectivity or temporary API outages.

Table schema mismatch:

Re‑run student_database.sql or DESCRIBE student and ensure columns exist as expected.

Development scripts
connect.py prints records from a sample database to verify MySQL connectivity.

whetherapi.py fetches weather for a prompted city from the terminal.

Git hygiene
Include a .gitignore like:
.env
.env.*
!.env.example
pycache/
*.py[cod]
venv/
.venv/
build/
dist/
.egg-info/
.DS_Store
Thumbs.db
.idea/
.vscode/
.pytest_cache/
.coverage
*.log

License
MIT License © 2025. Replace this with a different license if needed.

Acknowledgments
Weather data by WeatherAPI.

Tkinter for the GUI, requests for HTTP, mysql‑connector‑python for DB access.