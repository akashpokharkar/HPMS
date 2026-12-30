from collections import Counter


def disease_count(data):
    return Counter(p.disease.title() for p in data["patients"].values())


def doctor_workload(data):
    return Counter(data["doctors"][a.doctor_id].name
                   for a in data["appointments"].values()
                   if a.status != "Cancelled")


def total_revenue(data):
    return sum(b.total() for b in data["bills"].values())


def show_report(data):
    print(f"\nPatients: {len(data['patients'])}")
    print(f"Doctors: {len(data['doctors'])}")
    print(f"Appointments: {len(data['appointments'])}")
    print(f"Total billed: {total_revenue(data):.2f}")
    print("Diseases:", dict(disease_count(data)))
    print("Appointments per doctor:", dict(doctor_workload(data)))
