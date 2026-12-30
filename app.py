from flask import Flask, jsonify, request

app = Flask(__name__)

statuses = ["pending", "open", "closed"]
roles = ["owner", "agent", "requester"]
reviewers = ["recruiter", "viewer"]

applications = []
for i in range(1, 25):
    applications.append({
        "application_id": i,
        "role": roles[i % 3],
        "status": statuses[i % 3],
        "submitted_date": "2026-12-" + str((i % 28) + 1).zfill(2),
        "reviewer_role": reviewers[i % 2]
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/applications")
def get_applications():
    status = request.args.get("status")
    if status:
        result = [a for a in applications if a["status"] == status]
        return jsonify(result)
    return jsonify(applications)

@app.route("/applications/<int:app_id>/status", methods=["PATCH"])
def update_status(app_id):
    data = request.get_json()
    for a in applications:
        if a["application_id"] == app_id:
            a["status"] = data["status"]
            return jsonify(a)
    return jsonify({"error": "not found"}), 404

@app.route("/")
def dashboard():
    return """
    <style>
body{font-family:Arial;background:#f4f6fb;margin:30px;color:#222}
h1{color:#2563eb}
button{background:#2563eb;color:white;border:0;padding:8px 16px;margin-right:6px;border-radius:6px;cursor:pointer}
table{width:100%;background:white;border-collapse:collapse}
th{background:#2563eb;color:white;padding:10px;text-align:left}
td{padding:10px;border-bottom:1px solid #ddd}
select{padding:5px;border-radius:5px}
</style>

    <h1>Recruiter Dashboard</h1>
    <p>Total Applications: <span id='total'></span></p>
    <button onclick="loadData('')">All</button>
    <button onclick="loadData('pending')">Pending</button>
    <button onclick="loadData('open')">Open</button>
    <button onclick="loadData('closed')">Closed</button>
    <br><br>
    <table border='1' cellpadding='8'>
      <tr><th>ID</th><th>Role</th><th>Status</th><th>Submitted Date</th><th>Reviewer</th><th>Change Status</th></tr>
      <tbody id='rows'></tbody>
    </table>
    <script>
    async function loadData(status) {
      let url = '/applications';
      if (status) url += '?status=' + status;
      let res = await fetch(url);
      let data = await res.json();
      document.getElementById('total').innerText = data.length;
      let html = '';
      data.forEach(a => {
        html += `<tr><td>${a.application_id}</td><td>${a.role}</td><td>${a.status}</td><td>${a.submitted_date}</td><td>${a.reviewer_role}</td>
        <td><select onchange="changeStatus(${a.application_id}, this.value)">
        <option value=''>Select</option><option>pending</option><option>open</option><option>closed</option>
        </select></td></tr>`;
      });
      document.getElementById('rows').innerHTML = html;
    }
    async function changeStatus(id, status) {
      await fetch('/applications/' + id + '/status', {
        method: 'PATCH',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({status: status})
      });
      loadData('');
    }
    loadData('');
    </script>
    """

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, jsonify, request

app = Flask(__name__)

statuses = ["pending", "open", "closed"]
roles = ["owner", "agent", "requester"]
reviewers = ["recruiter", "viewer"]

applications = []
for i in range(1, 25):
    applications.append({
        "application_id": i,
        "role": roles[i % 3],
        "status": statuses[i % 3],
        "submitted_date": "2026-12-" + str((i % 28) + 1).zfill(2),
        "reviewer_role": reviewers[i % 2]
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/applications")
def get_applications():
    status = request.args.get("status")
    if status:
        result = [a for a in applications if a["status"] == status]
        return jsonify(result)
    return jsonify(applications)

@app.route("/applications/<int:app_id>/status", methods=["PATCH"])
def update_status(app_id):
    data = request.get_json()
    for a in applications:
        if a["application_id"] == app_id:
            a["status"] = data["status"]
            return jsonify(a)
    return jsonify({"error": "not found"}), 404

@app.route("/")
def dashboard():
    return """
    <h1>Recruiter Dashboard</h1>
    <p>Total Applications: <span id='total'></span></p>
    <button onclick="loadData('')">All</button>
    <button onclick="loadData('pending')">Pending</button>
    <button onclick="loadData('open')">Open</button>
    <button onclick="loadData('closed')">Closed</button>
    <br><br>
    <table border='1' cellpadding='8'>
      <tr><th>ID</th><th>Role</th><th>Status</th><th>Submitted Date</th><th>Reviewer</th><th>Change Status</th></tr>
      <tbody id='rows'></tbody>
    </table>
    <script>
    async function loadData(status) {
      let url = '/applications';
      if (status) url += '?status=' + status;
      let res = await fetch(url);
      let data = await res.json();
      document.getElementById('total').innerText = data.length;
      let html = '';
      data.forEach(a => {
        html += `<tr><td>${a.application_id}</td><td>${a.role}</td><td>${a.status}</td><td>${a.submitted_date}</td><td>${a.reviewer_role}</td>
        <td><select onchange="changeStatus(${a.application_id}, this.value)">
        <option value=''>Select</option><option>pending</option><option>open</option><option>closed</option>
        </select></td></tr>`;
      });
      document.getElementById('rows').innerHTML = html;
    }
    async function changeStatus(id, status) {
      await fetch('/applications/' + id + '/status', {
        method: 'PATCH',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({status: status})
      });
      loadData('');
    }
    loadData('');
    </script>
    """

if __name__ == "__main__":
    app.run(debug=True)
