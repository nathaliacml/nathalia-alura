from datetime import datetime
import json

from flask import Flask, redirect, render_template, request, url_for

from config import Config
from models import CalendarEvent, DataCategory, DataRecord, Doctor, db


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


@app.route("/")
def index():
    doctors = Doctor.query.order_by(Doctor.full_name.asc()).all()
    events = CalendarEvent.query.order_by(CalendarEvent.start_at.asc()).all()
    categories = DataCategory.query.order_by(DataCategory.name.asc()).all()
    records = DataRecord.query.order_by(DataRecord.created_at.desc()).limit(20).all()
    return render_template(
        "index.html",
        doctors=doctors,
        events=events,
        categories=categories,
        records=records,
    )


@app.route("/doctors", methods=["POST"])
def create_doctor():
    doctor = Doctor(
        full_name=request.form["full_name"],
        crm=request.form["crm"],
        specialty=request.form["specialty"],
        phone=request.form["phone"],
        email=request.form["email"],
        notes=request.form.get("notes"),
    )
    db.session.add(doctor)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/events", methods=["POST"])
def create_event():
    event = CalendarEvent(
        title=request.form["title"],
        description=request.form.get("description"),
        start_at=datetime.fromisoformat(request.form["start_at"]),
        end_at=datetime.fromisoformat(request.form["end_at"]),
        doctor_id=int(request.form["doctor_id"]),
    )
    db.session.add(event)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/categories", methods=["POST"])
def create_category():
    category = DataCategory(
        name=request.form["name"],
        description=request.form.get("description"),
    )
    db.session.add(category)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/records", methods=["POST"])
def create_record():
    payload = json.loads(request.form["payload_json"])
    record = DataRecord(
        category_id=int(request.form["category_id"]),
        label=request.form["label"],
        payload=payload,
    )
    db.session.add(record)
    db.session.commit()
    return redirect(url_for("index"))


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Banco de dados inicializado.")


if __name__ == "__main__":
    app.run(debug=True)
