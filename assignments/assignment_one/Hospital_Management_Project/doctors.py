from assignments.assignment_one.Hospital_Management_Project.hospital_person import hospitalPerson
from assignments.assignment_one.Hospital_Management_Project.utils import getDoctorFileConfig

doctorFilePath = getDoctorFileConfig()


class Doctor(hospitalPerson):

    def __init__(self, *args, specialization, shift):
        super().__init__(*args)
        self.specialization = specialization
        self.shift = shift

    def insertDoctorProfile(self):
        try:
            with open(doctorFilePath, "a") as file:
                doctor_profile_insertion = file.write(
                    f"{self.id},{self.name},{self.age},{self.gender},{self.phone},{self.specialization},{self.shift}\n")
                return doctor_profile_insertion
        except Exception as e:
            print("Something went wrong", e)
