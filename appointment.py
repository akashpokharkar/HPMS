class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date, status="Scheduled"):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.status = status

    def display(self):
        print(f"{self.appointment_id} | Patient {self.patient_id} | "
              f"Doctor {self.doctor_id} | {self.date} | {self.status}")
