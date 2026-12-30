import json
import os

from appointment import Appointment
from billing import Bill
from doctor import Doctor
from patient import Patient

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hospital_data.json")
CLASSES = {"patients": Patient, "doctors": Doctor,
           "appointments": Appointment, "bills": Bill}


def load_data():
    data = {key: {} for key in CLASSES}
    if os.path.exists(FILE):
        with open(FILE, encoding="utf-8") as f:
            saved = json.load(f)
        for key, cls in CLASSES.items():
            data[key] = {i: cls(**item) for i, item in saved.get(key, {}).items()}
    return data


def save_data(data):
    plain = {key: {i: vars(obj) for i, obj in records.items()}
             for key, records in data.items()}
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(plain, f, indent=4)
