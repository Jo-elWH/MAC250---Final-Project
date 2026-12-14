"""
Simple RPG database web app.

Requires:  pip install flask mysql-connector-python
Run:       python rpg_app.py
Open:      http://127.0.0.1:5000

Each table gets its own page with:
  - a table showing every row
  - a form to add a row (blank fields use the column's default or NULL)
  - a Delete button on every row

Report pages (right side of the nav bar) run the saved queries in REPORTS
and show the results read-only. Add a new report by adding an entry there.
"""

import re
import textwrap

import mysql.connector
from flask import Flask, abort, flash, redirect, render_template_string, request, url_for

# ---- Change these to match your MySQL setup ----
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Enter_Password_here",
    "database": "rpg_db",
}

TABLES = ["Accounts", "Guilds", "Zones", "Enemies", "Characters", "Enemies_Location"]

# Read-only report pages: link name -> SELECT query
# (no USE line needed: DB_CONFIG already picks the database)
REPORTS = {
    "Character Zones": """
        SELECT c.character_name, c.race, z.zone_name, z.zone_buff
        FROM Characters c
        JOIN Zones z ON z.zone_id = c.current_zone_id
    """,
    "Enemy Locations": """
        SELECT e.enemy_name, z.zone_name
        FROM Enemies e
        JOIN Enemies_Location el ON el.enemy_id = e.enemy_id
        JOIN Zones z ON z.zone_id = el.zone_id
    """,
    "Character Guilds": """
        SELECT c.character_name, c.race, g.guild_name
        FROM Characters c
        LEFT JOIN Guilds g ON g.guild_id = c.guild_id
    """,
}

app = Flask(__name__)
app.secret_key = "dev"  # needed for flash messages


def get_db():
    return mysql.connector.connect(**DB_CONFIG, autocommit=True)


def text(value):
    """Turn a DB value into display text (bytes from older connectors, None -> blank)."""
    if isinstance(value, (bytes, bytearray)):
        value = value.decode()
    return "" if value is None else str(value)


def table_info(cur, table):
    """Return column details for a table: name, enum options, FK target, PK/auto flags."""
    cur.execute(f"DESCRIBE `{table}`")
    described = [[text(v) for v in row] for row in cur.fetchall()]
    cur.execute(
        """SELECT COLUMN_NAME, REFERENCED_TABLE_NAME
           FROM information_schema.KEY_COLUMN_USAGE
           WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s
             AND REFERENCED_TABLE_NAME IS NOT NULL""",
        (table,),
    )
    fks = {text(c): text(r) for c, r in cur.fetchall()}
    columns = []
    for name, col_type, _null, key, _default, extra in described:
        columns.append({
            "name": name,
            "enum": re.findall(r"'([^']*)'", col_type) if col_type.startswith("enum") else None,
            "fk": fks.get(name),
            "pk": key == "PRI",
            "auto": "auto_increment" in extra,
        })
    return columns


PAGE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>RPG DB – {{ table }}</title>
  <style>
    body  { font-family: system-ui, sans-serif; margin: 0; background: #f4f4f6; color: #222; }
    nav   { background: #2b2d42; padding: 0 16px; }
    nav a { display: inline-block; color: #ddd; padding: 14px 12px; text-decoration: none; }
    nav a.active, nav a:hover { color: #fff; background: #44475f; }
    main  { padding: 20px; }
    table { border-collapse: collapse; background: #fff; width: 100%; }
    th, td { border: 1px solid #ddd; padding: 6px 10px; text-align: left; font-size: 14px; }
    th    { background: #eceef4; }
    form.add { background: #fff; border: 1px solid #ddd; padding: 16px; margin-top: 20px;
               display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }
    form.add label { display: flex; flex-direction: column; font-size: 13px; gap: 4px; }
    input, select { padding: 6px; font-size: 14px; }
    button { padding: 6px 14px; cursor: pointer; }
    .del   { background: #c0392b; color: #fff; border: none; }
    .flash { padding: 10px; margin-bottom: 16px; border-radius: 4px; }
    .error { background: #fde2e1; color: #8a1c14; }
    .ok    { background: #e1f5e4; color: #1d6b2d; }
    .hint  { color: #777; font-size: 13px; grid-column: 1 / -1; }
    nav .sep { display: inline-block; color: #777; padding: 0 8px; }
    pre.sql { background: #fff; border: 1px solid #ddd; padding: 12px; font-size: 13px; overflow-x: auto; }
  </style>
</head>
<body>
  <nav>
    {% for t in tables %}
      <a href="{{ url_for('show_table', table=t) }}" class="{{ 'active' if t == table }}">{{ t }}</a>
    {% endfor %}
    <span class="sep">|</span>
    {% for r in reports %}
      <a href="{{ url_for('show_report', name=r) }}" class="{{ 'active' if r == table }}">{{ r }}</a>
    {% endfor %}
  </nav>
  <main>
    {% for cat, msg in get_flashed_messages(with_categories=true) %}
      <div class="flash {{ cat }}">{{ msg }}</div>
    {% endfor %}

    <h2>{{ table }} ({{ rows|length }} rows)</h2>
    {% if sql %}<pre class="sql">{{ sql }}</pre>{% endif %}
    <table>
      <tr>{% for c in columns %}<th>{{ c.name }}</th>{% endfor %}{% if not sql %}<th></th>{% endif %}</tr>
      {% for row in rows %}
        <tr>
          {% for v in row %}<td>{{ v }}</td>{% endfor %}
          {% if not sql %}
          <td>
            <form method="post" action="{{ url_for('delete_row', table=table) }}"
                  onsubmit="return confirm('Delete this row?');">
              {% for c in columns %}{% if c.pk %}
                <input type="hidden" name="{{ c.name }}" value="{{ row[loop.index0] }}">
              {% endif %}{% endfor %}
              <button class="del">Delete</button>
            </form>
          </td>
          {% endif %}
        </tr>
      {% endfor %}
    </table>

    {% if not sql %}
    <form class="add" method="post" action="{{ url_for('add_row', table=table) }}">
      <strong style="grid-column: 1 / -1">Add to {{ table }}</strong>
      {% for c in columns if not c.auto %}
        <label>{{ c.name }}{% if c.fk %} (→ {{ c.fk }}){% endif %}
          {% if c.enum %}
            <select name="{{ c.name }}">
              <option value=""></option>
              {% for o in c.enum %}<option>{{ o }}</option>{% endfor %}
            </select>
          {% else %}
            <input name="{{ c.name }}">
          {% endif %}
        </label>
      {% endfor %}
      <span class="hint">Leave a field blank to use its default (or NULL).</span>
      <div><button>Add</button></div>
    </form>
    {% endif %}
  </main>
</body>
</html>
"""


def check_table(table):
    if table not in TABLES:  # only allow known table names in SQL
        abort(404)


@app.route("/")
def index():
    return redirect(url_for("show_table", table=TABLES[0]))


@app.route("/<table>")
def show_table(table):
    check_table(table)
    conn = get_db()
    cur = conn.cursor()
    columns = table_info(cur, table)
    cur.execute(f"SELECT * FROM `{table}`")
    rows = [[text(v) for v in row] for row in cur.fetchall()]
    conn.close()
    return render_template_string(PAGE, table=table, tables=TABLES, reports=REPORTS,
                                  columns=columns, rows=rows, sql=None)


@app.route("/report/<name>")
def show_report(name):
    if name not in REPORTS:
        abort(404)
    sql = REPORTS[name]
    conn = get_db()
    cur = conn.cursor()
    cur.execute(sql)
    columns = [{"name": d[0]} for d in cur.description]  # column names from the result
    rows = [[text(v) for v in row] for row in cur.fetchall()]
    conn.close()
    return render_template_string(PAGE, table=name, tables=TABLES, reports=REPORTS,
                                  columns=columns, rows=rows, sql=textwrap.dedent(sql).strip())


@app.route("/<table>/add", methods=["POST"])
def add_row(table):
    check_table(table)
    conn = get_db()
    cur = conn.cursor()
    allowed = {c["name"] for c in table_info(cur, table) if not c["auto"]}
    values = {k: v.strip() for k, v in request.form.items() if k in allowed and v.strip()}
    if not values:
        flash("Fill in at least one field.", "error")
    else:
        cols = ", ".join(f"`{c}`" for c in values)
        marks = ", ".join(["%s"] * len(values))
        try:
            cur.execute(f"INSERT INTO `{table}` ({cols}) VALUES ({marks})", list(values.values()))
            flash("Row added.", "ok")
        except mysql.connector.Error as err:
            flash(f"Could not add row: {err.msg}", "error")
    conn.close()
    return redirect(url_for("show_table", table=table))


@app.route("/<table>/delete", methods=["POST"])
def delete_row(table):
    check_table(table)
    conn = get_db()
    cur = conn.cursor()
    pk_cols = [c["name"] for c in table_info(cur, table) if c["pk"]]
    where = " AND ".join(f"`{c}` = %s" for c in pk_cols)
    try:
        cur.execute(f"DELETE FROM `{table}` WHERE {where}", [request.form[c] for c in pk_cols])
        flash("Row deleted.", "ok")
    except mysql.connector.Error as err:
        flash(f"Could not delete row: {err.msg}", "error")
    conn.close()
    return redirect(url_for("show_table", table=table))


if __name__ == "__main__":
    app.run(debug=True)
