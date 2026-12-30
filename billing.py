class Bill:
    def __init__(self, bill_id, patient_id, consultation_fee, medicine_fee):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.consultation_fee = consultation_fee
        self.medicine_fee = medicine_fee

    def total(self):
        return self.consultation_fee + self.medicine_fee

    def display(self):
        print(f"{self.bill_id} | Patient {self.patient_id} | "
              f"Consultation: {self.consultation_fee:.2f} | "
              f"Medicine: {self.medicine_fee:.2f} | Total: {self.total():.2f}")
