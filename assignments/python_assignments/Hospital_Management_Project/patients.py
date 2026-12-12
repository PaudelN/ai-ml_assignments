from assignments.assignment_one.Hospital_Management_Project.utils import getPatientFileConfig
from assignments.assignment_one.Hospital_Management_Project.hospital_person import hospitalPerson

patientFilePath = getPatientFileConfig()


class Patient(hospitalPerson):

    def __init__(self, *args, illness, visit_date):
        super().__init__(*args)
        self.illness = illness
        self.visit_date = visit_date

    def insertPatientProfile(self):
        try:
            with open(patientFilePath, "a") as file:
                patient_profile_insertion = file.write(
                    f"{self.id},{self.name},{self.age},{self.gender},{self.phone},{self.illness},{self.visit_date}\n")
                return patient_profile_insertion
        except Exception as e:
            print("Something went wrong", e)
