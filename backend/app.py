from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from db_config import get_connection

app = Flask(__name__)
CORS(app)

# Serve Frontend Page
@app.route("/")
def home():
    return render_template("index.html")

# Generate Status
@app.route("/generate", methods=["POST"])
def generate_status():
    data = request.json

    name = data["name"]
    status_type = data["status_type"]
    completed = data["completed"]
    in_progress = data["in_progress"]
    blockers = data["blockers"]
    notes = data["notes"]

    status_output = f"""
{status_type} Status Update

Name: {name}

Completed Tasks:
{completed}

In Progress:
{in_progress}

Blockers:
{blockers}

Additional Notes:
{notes}
"""

    conn = get_connection()
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS status_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            status_type TEXT,
            completed TEXT,
            in_progress TEXT,
            blockers TEXT,
            notes TEXT
        )
    """)

    # Insert data
    cursor.execute("""
        INSERT INTO status_reports 
        (name, status_type, completed, in_progress, blockers, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, status_type, completed, in_progress, blockers, notes))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"status": status_output})

if __name__ == "__main__":
    app.run(debug=True)
