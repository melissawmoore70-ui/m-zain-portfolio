"""Muhammad Zain portfolio — small backend + database.

Serves the static site and provides:
  POST /api/contact            save a contact-form message to SQLite
  GET  /api/gallery?category=  list admin-uploaded gallery items (public)
  POST /api/admin/login        admin login (password from ADMIN_PASSWORD env)
  POST /api/admin/logout
  GET  /api/admin/messages     list messages (admin only)
  DELETE /api/admin/messages/<id>
  POST /api/admin/gallery      upload an image + title + category (admin only)
  DELETE /api/admin/gallery/<id>
  GET  /admin                  admin panel page

Run:  ADMIN_PASSWORD=your-password python3 server.py
Port: PORT env var, default 5000. Binds 0.0.0.0 so previews/proxies can reach it.
"""
import hmac
import os
import sqlite3
import uuid
from functools import wraps

from flask import Flask, abort, jsonify, request, send_from_directory, session
from werkzeug.security import safe_join
from werkzeug.utils import secure_filename

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "data.db")
UPLOAD_DIR = os.path.join(BASE, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "zainadmin123")
ALLOWED_CATEGORIES = {"graphics", "video", "photography", "web", "healthcare"}
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}
DENIED_FILES = {"data.db", "server.py", ".gitignore", "requirements.txt"}
SERVED_EXTENSIONS = {".html", ".css", ".js", ".webp", ".svg", ".png", ".jpg", ".jpeg", ".gif", ".ico"}

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-going-live")


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS messages (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   contact TEXT NOT NULL,
                   service TEXT DEFAULT '',
                   message TEXT NOT NULL,
                   created_at TEXT DEFAULT CURRENT_TIMESTAMP
               )"""
        )
        conn.execute(
            """CREATE TABLE IF NOT EXISTS gallery (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT NOT NULL,
                   category TEXT NOT NULL,
                   image TEXT NOT NULL,
                   url TEXT DEFAULT '',
                   created_at TEXT DEFAULT CURRENT_TIMESTAMP
               )"""
        )


init_db()


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            return jsonify({"error": "unauthorized"}), 401
        return fn(*args, **kwargs)
    return wrapper


# ---------------- Public API ----------------

@app.get("/api/health")
def health():
    return jsonify({"ok": True, "service": "mz-portfolio-backend"})


@app.post("/api/contact")
def contact():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()[:80]
    contact = (data.get("contact") or "").strip()[:120]
    service = (data.get("service") or "").strip()[:60]
    message = (data.get("message") or "").strip()[:2000]
    if not name or not contact or not message:
        return jsonify({"error": "name, contact and message are required"}), 400
    with db() as conn:
        conn.execute(
            "INSERT INTO messages (name, contact, service, message) VALUES (?, ?, ?, ?)",
            (name, contact, service, message),
        )
    return jsonify({"ok": True}), 201


@app.get("/api/gallery")
def gallery_list():
    category = request.args.get("category", "").strip()
    with db() as conn:
        if category:
            rows = conn.execute(
                "SELECT * FROM gallery WHERE category = ? ORDER BY id DESC", (category,)
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM gallery ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


# ---------------- Admin API ----------------

@app.post("/api/admin/login")
def admin_login():
    data = request.get_json(silent=True) or {}
    password = data.get("password") or ""
    if hmac.compare_digest(password, ADMIN_PASSWORD):
        session["admin"] = True
        return jsonify({"ok": True})
    return jsonify({"error": "wrong password"}), 401


@app.post("/api/admin/logout")
def admin_logout():
    session.clear()
    return jsonify({"ok": True})


@app.get("/api/admin/messages")
@admin_required
def admin_messages():
    with db() as conn:
        rows = conn.execute("SELECT * FROM messages ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.delete("/api/admin/messages/<int:msg_id>")
@admin_required
def admin_delete_message(msg_id):
    with db() as conn:
        conn.execute("DELETE FROM messages WHERE id = ?", (msg_id,))
    return jsonify({"ok": True})


@app.post("/api/admin/gallery")
@admin_required
def admin_add_gallery():
    title = (request.form.get("title") or "").strip()[:120]
    category = (request.form.get("category") or "").strip().lower()
    url = (request.form.get("url") or "").strip()[:300]
    file = request.files.get("image")
    if not title or category not in ALLOWED_CATEGORIES:
        return jsonify({"error": "title and a valid category are required"}), 400
    if file is None or file.filename == "":
        return jsonify({"error": "an image file is required"}), 400
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "image must be png, jpg, webp or gif"}), 400
    filename = uuid.uuid4().hex + "." + ext
    file.save(os.path.join(UPLOAD_DIR, filename))
    image_path = "/uploads/" + filename
    with db() as conn:
        conn.execute(
            "INSERT INTO gallery (title, category, image, url) VALUES (?, ?, ?, ?)",
            (title, category, image_path, url),
        )
    return jsonify({"ok": True}), 201


@app.delete("/api/admin/gallery/<int:item_id>")
@admin_required
def admin_delete_gallery(item_id):
    with db() as conn:
        row = conn.execute("SELECT image FROM gallery WHERE id = ?", (item_id,)).fetchone()
        conn.execute("DELETE FROM gallery WHERE id = ?", (item_id,))
    if row and row["image"].startswith("/uploads/"):
        target = safe_join(BASE, row["image"].lstrip("/"))
        if target and os.path.exists(target):
            os.remove(target)
    return jsonify({"ok": True})


# ---------------- Pages / static files ----------------

@app.get("/admin")
def admin_page():
    return send_from_directory(BASE, "admin.html")


@app.get("/")
def home():
    return send_from_directory(BASE, "index.html")


@app.get("/<path:path>")
def serve_file(path):
    if path.startswith("api/") or path == "admin" or path in DENIED_FILES:
        abort(404)
    ext = os.path.splitext(path)[1].lower()
    if ext not in SERVED_EXTENSIONS:
        abort(404)
    target = safe_join(BASE, path)
    if not target or not os.path.isfile(target):
        abort(404)
    return send_from_directory(BASE, path)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
