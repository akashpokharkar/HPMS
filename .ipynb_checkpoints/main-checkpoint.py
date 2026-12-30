from datetime import datetime

from analysis import show_report
from appointment import Appointment
from billing import Bill
from doctor import Doctor
from patient import Patient
from storage import load_data, save_data
from visualization import show_charts


def ask(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def ask_number(prompt, kind=float):
    while True:
        try:
            value = kind(ask(prompt))
            if 0 <= value < float("inf"):
                return value
        except ValueError:
            pass
        print("Enter a valid non-negative number.")


def ask_date(prompt):
    while True:
        value = ask(prompt)
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Use the format YYYY-MM-DD.")


def next_id(records, prefix):
    return f"{prefix}{len(records) + 1:03d}"


def show_all(records):
    if not records:
        print("No records found.")
    for item in records.values():
        item.display()


def add(data, key, item_id, item):
    data[key][item_id] = item
    save_data(data)
    print(f"Saved with ID {item_id}")


def add_patient(data):
    i = next_id(data["patients"], "P")
    add(data, "patients", i, Patient(i, ask("Name: "), ask_number("Age: ", int),
                                     ask("Gender: "), ask("Disease: ")))


def add_doctor(data):
    i = next_id(data["doctors"], "D")
    add(data, "doctors", i, Doctor(i, ask("Name: "), ask("Specialization: ")))


def book_appointment(data):
    patient_id = ask("Patient ID: ").upper()
    doctor_id = ask("Doctor ID: ").upper()
    if patient_id not in data["patients"] or doctor_id not in data["doctors"]:
        print("Patient or doctor not found.")
        return
    i = next_id(data["appointments"], "A")
    add(data, "appointments", i,
        Appointment(i, patient_id, doctor_id, ask_date("Date (YYYY-MM-DD): ")))


def update_status(data):
    appt = data["appointments"].get(ask("Appointment ID: ").upper())
    if not appt:
        print("Appointment not found.")
        return
    status = ask("New status (Scheduled/Completed/Cancelled): ").title()
    if status not in ("Scheduled", "Completed", "Cancelled"):
        print("Invalid status.")
        return
    appt.status = status
    save_data(data)
    print("Status updated.")


def create_bill(data):
    patient_id = ask("Patient ID: ").upper()
    if patient_id not in data["patients"]:
        print("Patient not found.")
        return
    i = next_id(data["bills"], "B")
    bill = Bill(i, patient_id, ask_number("Consultation fee: "),
                ask_number("Medicine fee: "))
    add(data, "bills", i, bill)
    bill.display()


def menu(title, options):
    """options is a list of (label, function). 0 goes back."""
    while True:
        print(f"\n--- {title} ---")
        for number, (label, _) in enumerate(options, 1):
            print(f"{number}. {label}")
        print("0. Back / Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        if choice.isdecimal() and 1 <= int(choice) <= len(options):
            options[int(choice) - 1][1]()
        else:
            print("Invalid choice.")


def main():
    data = load_data()
    menu("Hospital Management System", [
        ("Patient Management", lambda: menu("Patients", [
            ("Add patient", lambda: add_patient(data)),
            ("View patients", lambda: show_all(data["patients"]))])),
        ("Doctor Management", lambda: menu("Doctors", [
            ("Add doctor", lambda: add_doctor(data)),
            ("View doctors", lambda: show_all(data["doctors"]))])),
        ("Appointment Management", lambda: menu("Appointments", [
            ("Book appointment", lambda: book_appointment(data)),
            ("View appointments", lambda: show_all(data["appointments"])),
            ("Update status", lambda: update_status(data))])),
        ("Billing", lambda: menu("Billing", [
            ("Create bill", lambda: create_bill(data)),
            ("View bills", lambda: show_all(data["bills"]))])),
        ("Analysis report", lambda: show_report(data)),
        ("Charts", lambda: show_charts(data)),
    ])
    print("Goodbye!")


if __name__ == "__main__":
    main()
