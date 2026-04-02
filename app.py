# ============================================================
# Project Title : Event Management Website
# File          : app.py (Flask Application Entry Point)
# Student Name  : Amit
# Roll Number   : 2301010471
# Date          : April 2025
# ============================================================

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, jsonify
)
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = "eventsecret2025xk"

# ── In-memory data store 
# Each event is a plain dict; 'id' is a short unique string.

EVENTS = [
    {
        "id": "e1",
        "name": "TechFest 2025",
        "date": "2025-05-15",
        "time": "10:00",
        "venue": "Main Auditorium, Block A",
        "category": "Technology",
        "description": (
            "India's biggest inter-college technology festival featuring "
            "hackathons, robotics, AI demos, and keynote talks from industry "
            "leaders. Don't miss the drone-racing finals!"
        ),
        "image": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=600&q=80",
        "capacity": 500,
        "rsvp": 312,
    },
    {
        "id": "e2",
        "name": "Cultural Night",
        "date": "2025-05-22",
        "time": "18:30",
        "venue": "Open-Air Theatre, Block C",
        "category": "Cultural",
        "description": (
            "A vibrant evening of music, dance, drama, and stand-up comedy "
            "celebrating the diverse cultures of our campus community. "
            "Live band, light show, and food stalls included."
        ),
        "image": "https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600&q=80",
        "capacity": 800,
        "rsvp": 524,
    },
    {
        "id": "e3",
        "name": "Sports Day 2025",
        "date": "2025-06-01",
        "time": "08:00",
        "venue": "University Ground & Sports Complex",
        "category": "Sports",
        "description": (
            "Annual inter-department sports tournament covering cricket, "
            "football, badminton, athletics, and chess. Prizes worth "
            "₹50,000 to be won. Registration closes 3 days before the event."
        ),
        "image": "https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=600&q=80",
        "capacity": 1000,
        "rsvp": 478,
    },
    {
        "id": "e4",
        "name": "Workshop: Web Dev Bootcamp",
        "date": "2025-05-30",
        "time": "09:30",
        "venue": "Lab 204, IT Block",
        "category": "Workshop",
        "description": (
            "Hands-on two-day bootcamp on building full-stack web applications "
            "with React and Node.js. Limited to 40 participants. Bring your "
            "laptop. Completion certificate will be issued."
        ),
        "image": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600&q=80",
        "capacity": 40,
        "rsvp": 38,
    },
    {
        "id": "e5",
        "name": "Startup Pitch Day",
        "date": "2025-06-10",
        "time": "11:00",
        "venue": "Seminar Hall, Admin Block",
        "category": "Business",
        "description": (
            "Present your startup idea to a panel of investors and mentors. "
            "Top three ideas get seed funding up to ₹1,00,000. Open to all "
            "students and recent alumni."
        ),
        "image": "https://images.unsplash.com/photo-1559136555-9303baea8ebd?w=600&q=80",
        "capacity": 200,
        "rsvp": 89,
    },
    {
        "id": "e6",
        "name": "Photography Exhibition",
        "date": "2025-06-15",
        "time": "10:00",
        "venue": "Gallery Hall, Fine Arts Block",
        "category": "Arts",
        "description": (
            "A curated showcase of student photography from the semester-long "
            "competition. Over 150 prints across genres — portrait, landscape, "
            "street, and abstract. Open to the public."
        ),
        "image": "https://images.unsplash.com/photo-1452587925148-ce544e77e70d?w=600&q=80",
        "capacity": 300,
        "rsvp": 145,
    },
]

# Stores submitted registrations
REGISTRATIONS = []

CATEGORIES = ["Technology", "Cultural", "Sports", "Workshop", "Business", "Arts"]


# ── Helpers ───────────────────────────────────────────────────────────────────

def get_event(event_id):
    return next((e for e in EVENTS if e["id"] == event_id), None)


def fmt_date(date_str):
    """Return a human-friendly date like 'May 15, 2025'."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%b %d, %Y")
    except Exception:
        return date_str


app.jinja_env.filters["fmtdate"] = fmt_date


# ── Public Routes ─────────────────────────────────────────────────────────────

@app.route("/")
def index():
    upcoming = sorted(EVENTS, key=lambda e: e["date"])[:3]
    return render_template("index.html", upcoming=upcoming)


@app.route("/events")
def events():
    category = request.args.get("category", "all")
    if category != "all":
        filtered = [e for e in EVENTS if e["category"] == category]
    else:
        filtered = EVENTS
    return render_template(
        "events.html",
        events=filtered,
        categories=CATEGORIES,
        selected_category=category,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name    = request.form.get("name", "").strip()
        email   = request.form.get("email", "").strip()
        phone   = request.form.get("phone", "").strip()
        eid     = request.form.get("event_id", "").strip()
        tickets = request.form.get("tickets", "1").strip()

        # Server-side validation
        errors = []
        if not name:
            errors.append("Full name is required.")
        if not email or "@" not in email:
            errors.append("A valid email address is required.")
        if not phone or not phone.isdigit() or len(phone) < 10:
            errors.append("Phone number must be at least 10 digits.")
        if not eid or not get_event(eid):
            errors.append("Please select a valid event.")
        try:
            t = int(tickets)
            if t < 1 or t > 10:
                raise ValueError
        except ValueError:
            errors.append("Number of tickets must be between 1 and 10.")

        if errors:
            for err in errors:
                flash(err, "error")
            return redirect(url_for("register", event_id=eid))

        # Save registration and bump RSVP counter
        REGISTRATIONS.append({
            "id": str(uuid.uuid4())[:8],
            "name": name,
            "email": email,
            "phone": phone,
            "event_id": eid,
            "tickets": int(tickets),
            "registered_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        ev = get_event(eid)
        if ev:
            ev["rsvp"] = ev.get("rsvp", 0) + int(tickets)

        flash(f"You're registered for '{ev['name']}'. See you there! 🎉", "success")
        return redirect(url_for("register"))

    selected_event = request.args.get("event_id", "")
    return render_template("register.html", events=EVENTS, selected_event=selected_event)


# ── Admin Routes ──────────────────────────────────────────────────────────────

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == "admin" and password == "admin123":
            session["admin_logged_in"] = True
            flash("Welcome back, Admin!", "success")
            return redirect(url_for("admin"))
        flash("Invalid credentials. Try admin / admin123.", "error")
    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_logged_in", None)
    flash("Logged out successfully.", "success")
    return redirect(url_for("index"))


@app.route("/admin")
def admin():
    if not session.get("admin_logged_in"):
        flash("Please log in to access the admin panel.", "error")
        return redirect(url_for("admin_login"))
    return render_template("admin.html", events=EVENTS, registrations=REGISTRATIONS)


@app.route("/admin/add", methods=["POST"])
def admin_add():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    name    = request.form.get("name", "").strip()
    date    = request.form.get("date", "").strip()
    time    = request.form.get("time", "").strip()
    venue   = request.form.get("venue", "").strip()
    cat     = request.form.get("category", "").strip()
    desc    = request.form.get("description", "").strip()
    image   = request.form.get("image", "").strip()
    cap     = request.form.get("capacity", "100").strip()

    if not name or not date or not venue:
        flash("Name, date, and venue are required.", "error")
        return redirect(url_for("admin"))

    EVENTS.append({
        "id": "e" + str(uuid.uuid4())[:6],
        "name": name,
        "date": date,
        "time": time,
        "venue": venue,
        "category": cat or "General",
        "description": desc,
        "image": image or "https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600&q=80",
        "capacity": int(cap) if cap.isdigit() else 100,
        "rsvp": 0,
    })
    flash(f"Event '{name}' added successfully!", "success")
    return redirect(url_for("admin"))


@app.route("/admin/edit/<event_id>", methods=["GET", "POST"])
def admin_edit(event_id):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    ev = get_event(event_id)
    if not ev:
        flash("Event not found.", "error")
        return redirect(url_for("admin"))

    if request.method == "POST":
        ev["name"]        = request.form.get("name", ev["name"]).strip()
        ev["date"]        = request.form.get("date", ev["date"]).strip()
        ev["time"]        = request.form.get("time", ev["time"]).strip()
        ev["venue"]       = request.form.get("venue", ev["venue"]).strip()
        ev["category"]    = request.form.get("category", ev["category"]).strip()
        ev["description"] = request.form.get("description", ev["description"]).strip()
        ev["image"]       = request.form.get("image", ev["image"]).strip()
        cap = request.form.get("capacity", str(ev["capacity"])).strip()
        ev["capacity"]    = int(cap) if cap.isdigit() else ev["capacity"]
        flash(f"Event '{ev['name']}' updated!", "success")
        return redirect(url_for("admin"))

    return render_template("admin_edit.html", event=ev, categories=CATEGORIES)


@app.route("/admin/delete/<event_id>", methods=["POST"])
def admin_delete(event_id):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    global EVENTS
    ev = get_event(event_id)
    if ev:
        EVENTS = [e for e in EVENTS if e["id"] != event_id]
        flash(f"Event '{ev['name']}' deleted.", "success")
    else:
        flash("Event not found.", "error")
    return redirect(url_for("admin"))


# ── API (used by live search JS) ──────────────────────────────────────────────

@app.route("/api/events")
def api_events():
    q = request.args.get("q", "").lower()
    cat = request.args.get("category", "all")
    results = EVENTS
    if cat != "all":
        results = [e for e in results if e["category"] == cat]
    if q:
        results = [
            e for e in results
            if q in e["name"].lower()
            or q in e["venue"].lower()
            or q in e["description"].lower()
        ]
    return jsonify(results)


# ── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
