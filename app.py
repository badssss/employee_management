from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

DATA_FILE = "employees.json"

# ── Helpers ──────────────────────────────────────────────────────────────────

def load_employees():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_employees(employees):
    with open(DATA_FILE, "w") as f:
        json.dump(employees, f, indent=2)

def next_id(employees):
    return max((e["id"] for e in employees), default=0) + 1

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return jsonify({
        "message": "Welcome to the Employee Management API",
        "endpoints": {
            "GET    /employees":          "List all employees",
            "GET    /employees/<id>":     "Get a single employee",
            "POST   /employees":          "Add a new employee",
            "PUT    /employees/<id>":     "Update an employee",
            "DELETE /employees/<id>":     "Delete an employee"
        }
    })

# GET all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    employees = load_employees()
    return jsonify({"count": len(employees), "employees": employees}), 200

# GET single employee
@app.route("/employees/<int:emp_id>", methods=["GET"])
def get_employee(emp_id):
    employees = load_employees()
    employee = next((e for e in employees if e["id"] == emp_id), None)
    if not employee:
        return jsonify({"error": f"Employee with id {emp_id} not found"}), 404
    return jsonify(employee), 200

# POST — add new employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()
    required = ["name", "department", "position", "salary", "email"]
    missing = [field for field in required if field not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    employees = load_employees()
    new_employee = {
        "id":         next_id(employees),
        "name":       data["name"],
        "department": data["department"],
        "position":   data["position"],
        "salary":     data["salary"],
        "email":      data["email"]
    }
    employees.append(new_employee)
    save_employees(employees)
    return jsonify({"message": "Employee added", "employee": new_employee}), 201

# PUT — update employee
@app.route("/employees/<int:emp_id>", methods=["PUT"])
def update_employee(emp_id):
    employees = load_employees()
    employee = next((e for e in employees if e["id"] == emp_id), None)
    if not employee:
        return jsonify({"error": f"Employee with id {emp_id} not found"}), 404

    data = request.get_json()
    updatable = ["name", "department", "position", "salary", "email"]
    for field in updatable:
        if field in data:
            employee[field] = data[field]

    save_employees(employees)
    return jsonify({"message": "Employee updated", "employee": employee}), 200

# DELETE — remove employee
@app.route("/employees/<int:emp_id>", methods=["DELETE"])
def delete_employee(emp_id):
    employees = load_employees()
    employee = next((e for e in employees if e["id"] == emp_id), None)
    if not employee:
        return jsonify({"error": f"Employee with id {emp_id} not found"}), 404

    employees = [e for e in employees if e["id"] != emp_id]
    save_employees(employees)
    return jsonify({"message": f"Employee {emp_id} deleted successfully"}), 200

# ── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)