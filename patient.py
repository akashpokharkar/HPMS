class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease

    def display(self):
        print(f"{self.patient_id} | {self.name} | {self.age} | {self.gender} | {self.disease}")
