# Secure, Beautiful & Fast Mobile‑friendly Flask website
# Project: Nemalladinne People Search

from flask import Flask, render_template_string, request, redirect, session
import pandas as pd
from difflib import get_close_matches

app = Flask(__name__)
app.secret_key = "change_this_to_random_secret_key_12345"

# ===== LOGIN DETAILS =====
USERNAME = "simham shadrak"
PASSWORD = "shadrak9949"

# ===== LOAD EXCEL DATA =====
excel_file = "HT__ NEMALLADINNE .xlsx"
df = pd.read_excel(excel_file)
df = df.astype(str)

# ================= LOGIN PAGE =================
LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Nemalladinne People Search - Login</title>
<style>
body {
    margin:0;
    font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(135deg, #4facfe, #00f2fe);
    height:100vh;
    display:flex;
    align-items:center;
    justify-content:center;
}
.box {
    background:white;
    padding:30px;
    border-radius:16px;
    box-shadow:0 10px 25px rgba(0,0,0,0.2);
    width:320px;
}
h2 { text-align:center; margin-bottom:20px; }
input, button {
    width:100%;
    padding:12px;
    margin-top:12px;
    font-size:16px;
    border-radius:10px;
    border:1px solid #ddd;
}
button {
    background:#007bff;
    color:white;
    border:none;
    font-weight:bold;
}
button:hover { background:#0056b3; }
.error { color:red; text-align:center; }
</style>
</head>
<body>
<div class="box">
<h2>Nemalladinne Login</h2>
<form method="POST">
<input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Login</button>
</form>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
</div>
</body>
</html>
"""

# ================= SEARCH PAGE =================
SEARCH_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Nemalladinne People Search</title>
<style>
body {
    margin:0;
    font-family:'Segoe UI', sans-serif;
    background:#f4f7fb;
}
.header {
    background:linear-gradient(135deg,#43cea2,#185a9d);
    color:white;
    padding:20px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
}
.container {
    max-width:700px;
    margin:auto;
    padding:20px;
}
.search-box {
    display:flex;
    gap:10px;
}
input {
    flex:1;
    padding:14px;
    font-size:16px;
    border-radius:12px;
    border:1px solid #ccc;
}
button {
    padding:14px 18px;
    background:#28a745;
    color:white;
    border:none;
    border-radius:12px;
    font-size:16px;
    font-weight:bold;
}
button:hover { background:#1e7e34; }
.card {
    margin-top:20px;
    background:white;
    border-radius:16px;
    box-shadow:0 6px 18px rgba(0,0,0,0.08);
    overflow:auto;
}
th, td {
    padding:12px;
    border-bottom:1px solid #eee;
    font-size:14px;
}
th { background:#fafafa; }
.logout {
    display:block;
    margin-top:18px;
    text-align:center;
    color:#d9534f;
    font-weight:bold;
    text-decoration:none;
}
.no-data {
    padding:20px;
    text-align:center;
    color:red;
    font-weight:bold;
}
</style>
</head>
<body>
<div class="header">Nemalladinne People Search</div>

<div class="container">
<form method="POST">
<div class="search-box">
<input type="text" name="query" placeholder="Search by Name, Number, Aadhaar..." required>
<button type="submit">Search</button>
</div>
</form>

{% if tables %}
<div class="card">{{ tables|safe }}</div>
{% endif %}

<a class="logout" href="/logout">Logout</a>
</div>
</body>
</html>
"""

# ================= LOGIN ROUTE =================
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if request.form['username'] == USERNAME and request.form['password'] == PASSWORD:
            session['user'] = USERNAME
            return redirect('/')
        else:
            error = "Wrong username or password"
    return render_template_string(LOGIN_HTML, error=error)


# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ================= SEARCH PAGE =================
@app.route('/', methods=['GET', 'POST'])
def index():
    if 'user' not in session:
        return redirect('/login')

    tables = None

    if request.method == 'POST':
        query = request.form['query'].lower()

        mask = df.apply(lambda row: row.str.lower().str.contains(query, na=False)).any(axis=1)
        results = df[mask]

        if results.empty:
            all_values = df.apply(lambda x: ' '.join(x), axis=1).tolist()
            matches = get_close_matches(query, all_values, n=5, cutoff=0.5)
            results = df[df.apply(lambda row: ' '.join(row) in matches, axis=1)]

        if not results.empty:
            tables = results.to_html(index=False)
        else:
            tables = '<div class="no-data">No close match found</div>'

    return render_template_string(SEARCH_HTML, tables=tables)


# ================= RUN APP =================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
