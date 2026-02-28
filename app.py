import os
import hashlib
import sqlite3
from flask import Flask, render_template, request, redirect, session, g

app = Flask(__name__)
app.secret_key = "skillgap_secret"

DATABASE = "database.db"

# -----------------------------
# DB CONNECTION
# -----------------------------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop("db", None)
    if db:
        db.close()

# -----------------------------
# INIT DB
# -----------------------------
def init_db():
    if not os.path.exists(DATABASE):
        with sqlite3.connect(DATABASE) as con:
            with open("database.sql") as f:
                con.executescript(f.read())
        print("✅ Database created")

init_db()

# -----------------------------
# HOME
# -----------------------------
@app.route("/")
def index():
    return render_template("index.html")


# -----------------------------
# REGISTER
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = hashlib.sha256(request.form["password"].encode()).hexdigest()
        year = int(request.form["year"])

        db = get_db()

        db.execute("""
            INSERT INTO users (name, email, password, year_of_study)
            VALUES (?, ?, ?, ?)
        """, (name, email, password, year))

        db.commit()

        return redirect("/login")

    return render_template("register.html")

# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = hashlib.sha256(request.form["password"].encode()).hexdigest()

        user = get_db().execute("""
            SELECT * FROM users
            WHERE email=? AND password=?
        """, (email, password)).fetchone()

        if user:
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect("/home")

    return render_template("login.html")

# -----------------------------
# HOME
# -----------------------------
@app.route("/home")
def home():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    profile = db.execute("""
        SELECT career_objective FROM users WHERE id=?
    """, (session["user_id"],)).fetchone()

    profile_exists = profile["career_objective"] is not None

    return render_template(
        "home.html",
        profile_exists=profile_exists
    )
# -----------------------------
# PROFILE
# -----------------------------
@app.route("/profile", methods=["GET", "POST"])
def profile():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    if request.method == "POST":

        role_id = request.form["career_objective"]

        db.execute("""
            UPDATE users SET career_objective=?
            WHERE id=?
        """, (role_id, session["user_id"]))

        db.commit()

        return redirect("/assessment")

    roles = db.execute("SELECT * FROM roles").fetchall()

    return render_template("profile.html", roles=roles)

# -----------------------------
# ASSESSMENT PAGE
# -----------------------------
@app.route("/assessment")
def assessment():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    role_id = db.execute("""
        SELECT career_objective FROM users WHERE id=?
    """, (session["user_id"],)).fetchone()["career_objective"]

    if role_id is None:
        return redirect("/profile")

    core_skills = db.execute("""
        SELECT skill_name FROM role_skills
        WHERE role_id=? AND skill_type='Core'
    """, (role_id,)).fetchall()

    role_skills = db.execute("""
        SELECT skill_name FROM role_skills
        WHERE role_id=? AND skill_type='Role-Specific'
    """, (role_id,)).fetchall()

    return render_template(
        "assessment.html",
        core_skills=[s["skill_name"] for s in core_skills],
        role_skills=[s["skill_name"] for s in role_skills]
    )

# -----------------------------
# SAVE ASSESSMENT
# -----------------------------
@app.route("/save-assessment", methods=["POST"])
def save_assessment():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    career_id = db.execute("""
        SELECT career_objective FROM users WHERE id=?
    """, (session["user_id"],)).fetchone()["career_objective"]

    db.execute("DELETE FROM student_skills WHERE user_id=?", (session["user_id"],))

    for skill, level in request.form.items():

        db.execute("""
            INSERT INTO student_skills
            (user_id, role_id, skill_name, student_level)
            VALUES (?, ?, ?, ?)
        """, (session["user_id"], career_id, skill, level))

    db.commit()

    return redirect("/skill-gap-analysis")

# -----------------------------
# SKILL GAP ANALYSIS
# -----------------------------
@app.route("/skill-gap-analysis")
def skill_gap_analysis():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    profile = db.execute("""
        SELECT career_objective FROM users WHERE id=?
    """, (session["user_id"],)).fetchone()

    if profile["career_objective"] is None:
        return redirect("/profile")

    role_id = profile["career_objective"]

    role = db.execute("SELECT role_name FROM roles WHERE id=?",
                      (role_id,)).fetchone()["role_name"]

    industry = db.execute("""
        SELECT skill_name, expected_level
        FROM role_skills WHERE role_id=?
    """, (role_id,)).fetchall()

    student = db.execute("""
        SELECT skill_name, student_level
        FROM student_skills
        WHERE user_id=? AND role_id=?
    """, (session["user_id"], role_id)).fetchall()

    student_dict = {s["skill_name"]: s["student_level"] for s in student}

    skills = []
    student_levels = []
    industry_levels = []

    for row in industry:
        skills.append(row["skill_name"])
        industry_levels.append(row["expected_level"])
        student_levels.append(student_dict.get(row["skill_name"], 0))

    readiness = round(
        (sum(student_levels) / sum(industry_levels)) * 100, 2
    ) if industry_levels else 0

    return render_template(
        "skill_gap.html",
        career=role,
        readiness=readiness,
        skills=skills,
        student_levels=student_levels,
        industry_levels=industry_levels
    )

# -----------------------------
# RECOMMENDATIONS
# -----------------------------
@app.route("/recommendations")
def view_recommendations():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    user = db.execute("""
        SELECT career_objective, year_of_study
        FROM users WHERE id=?
    """, (session["user_id"],)).fetchone()

    role_id = user["career_objective"]

    role = db.execute("""
        SELECT role_name FROM roles WHERE id=?
    """, (role_id,)).fetchone()["role_name"]

    industry = db.execute("""
        SELECT skill_name, expected_level
        FROM role_skills WHERE role_id=?
    """, (role_id,)).fetchall()

    student = db.execute("""
        SELECT skill_name, student_level
        FROM student_skills
        WHERE user_id=? AND role_id=?
    """, (session["user_id"], role_id)).fetchall()

    student_dict = {s["skill_name"]: s["student_level"] for s in student}

    recommendations = []
    total_gap = 0
    max_gap = 0

    icons = {
        "SQL": "🗄️",
        "Python": "🐍",
        "Communication": "💬",
        "Problem Solving": "🧠",
        "Logical Reasoning": "🔍"
    }

    for row in industry:

        skill = row["skill_name"]
        required = row["expected_level"]
        current = student_dict.get(skill, 0)

        gap = required - current

        max_gap += required
        total_gap += max(gap, 0)

        if gap <= 0:
            continue

        if gap >= 4:
            priority = "High"
            color = "#ff5252"
            message = "Start from fundamentals and follow a structured roadmap."
        elif gap >= 2:
            priority = "Medium"
            color = "#ff9800"
            message = "Take a structured course and build 2–3 projects."
        else:
            priority = "Low"
            color = "#00e676"
            message = "You are nearly industry ready. Focus on advanced projects."

        skill_tips = {
            "SQL": ["Practice JOINs", "Build student DB", "Use MySQL Workbench"],
            "Python": ["Build Flask app", "Work with datasets", "Practice problems"],
            "Communication": ["Mock interviews", "Group discussion", "Presentation"],
            "Problem Solving": ["Solve 50 DSA problems", "Focus on arrays & strings"]
        }

        tips = skill_tips.get(skill, ["Practice consistently", "Build mini projects"])

        recommendations.append({
            "skill": skill,
            "icon": icons.get(skill, "⭐"),
            "gap": gap,
            "priority": priority,
            "color": color,
            "message": message,
            "tips": tips,
            "progress": gap * 20
        })

    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    recommendations.sort(key=lambda x: priority_order[x["priority"]])

    readiness = int((1 - (total_gap / max_gap)) * 100) if max_gap else 100

    return render_template(
        "recommendations.html",
        role=role,
        recommendations=recommendations,
        readiness=readiness
    )
# ---------------- ADMIN LOGIN ----------------
@app.route("/admin", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect("/admin/dashboard")
        else:
            return render_template("admin_login.html", error="Invalid credentials")

    return render_template("admin_login.html")

# ---------------- ADMIN DASHBOARD ----------------
@app.route("/admin/dashboard")
def admin_dashboard():

    if "admin" not in session:
        return redirect("/admin")

    db = get_db()

    total_users = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    total_roles = db.execute("SELECT COUNT(*) FROM roles").fetchone()[0]
    total_assessments = db.execute("SELECT COUNT(*) FROM student_skills").fetchone()[0]

    users = db.execute("""
        SELECT users.name, users.email, users.year_of_study, roles.role_name
        FROM users
        LEFT JOIN roles ON users.career_objective = roles.id
    """).fetchall()

    return render_template("admin_dashboard.html",
                           total_users=total_users,
                           total_roles=total_roles,
                           total_assessments=total_assessments,
                           users=users)

# ---------------- ADMIN LOGOUT ----------------
@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    return redirect("/admin")



# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
