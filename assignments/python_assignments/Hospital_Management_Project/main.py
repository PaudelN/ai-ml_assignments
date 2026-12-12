import uuid
from patients import Patient
from utils import getAllData, getDoctorFileConfig, getPatientFileConfig, searchData, updateData, deleteData
from doctors import Doctor

doctorFilePath = getDoctorFileConfig()
patientFilePath = getPatientFileConfig()


main_menu = """
---------------------------------
    HOSPITAL MANAGEMENT SYSTEM
---------------------------------
1. Doctor
2. Patient
---------------------------------
3. Exit

"""

doc_menu = """
---------------------------------
    Doctor's Profile
---------------------------------
1. Insert Doctor's Profile
2. Display All Doctors
3. Search a Doctor
4. Update a Doctor's Profile
5. Delete a Doctor's Profile
---------------------------------
6. Exit

"""

patient_menu = """
---------------------------------
    Patient's Profile
---------------------------------
1. Insert Patient's Profile
2. Display All Patient
3. Search a Patient
4. Update a Patient's Profile
5. Delete a Patient's Profile
---------------------------------
6. Exit

"""

while True:
    print(main_menu)
    main_menu_choice = int(input("Enter your role (1/2): "))

    if main_menu_choice == 1:
        while True:
            print(doc_menu)
            doc_menu_choice = int(input("Enter your choice:  "))

            if doc_menu_choice == 1:
                doctor_id = uuid.uuid4()
                name = input("Enter doctor's name: ")
                age = int(input("Enter doctor's age: "))
                gender = input("Enter gender: ")
                phone = input("Enter phone number: ")
                specialization = input("Enter doctor's specialization: ")
                shift = input("Enter doctor's shift: ")

                doctor_insertion = Doctor(
                    doctor_id, name, age, gender, phone, specialization=specialization, shift=shift)
                doctor_insertion.insertDoctorProfile()

                print("\nDoctor's Profile Inserted Successfully")

            elif doc_menu_choice == 2:
                data = getAllData(doctorFilePath)
                for items in data:

                    print(f"""
                    ---------------------------------
                            Doctor's Detail
                    ---------------------------------
                    Name: {items[1]}
                    Age: {items[2]}
                    Gender: {items[3].capitalize()}
                    Phone: {items[4]}
                    Specialization: {items[5]}
                    Shift: {items[6]}
                    ---------------------------------
                    """)

            elif doc_menu_choice == 3:
                search_input = input("Search for your data: ")
                search_response = searchData(
                    file_path=doctorFilePath, search_input=search_input)
                print("\nThe item you searched for is: ", search_response)

            elif doc_menu_choice == 4:
                search_input = input(
                    "Search for your data who you wanna update: ")
                updateData(file_path=doctorFilePath, search_input=search_input)

            elif doc_menu_choice == 5:
                search_input = input(
                    "Search for your data who you wanna delete: ")
                deleteData(file_path=doctorFilePath, search_input=search_input)

            if doc_menu_choice == 6:
                break

    elif main_menu_choice == 2:
        while True:
            print(patient_menu)
            patient_menu_choice = int(input("Enter your choice: "))

            if patient_menu_choice == 1:
                patient_id = uuid.uuid4()
                name = input("Enter patient's name: ")
                age = int(input("Enter patient's age: "))
                gender = input("Enter gender: ")
                phone = input("Enter phone number: ")
                illness = input("Enter patients's illness: ")
                visit_date = input("Enter patients's visit date: ")

                patient_insertion = Patient(
                    patient_id, name, age, gender, phone, illness=illness, visit_date=visit_date)
                patient_insertion.insertPatientProfile()

                print("\n Patient's Profile Inserted Successfully")

            elif patient_menu_choice == 2:
                data = getAllData(patientFilePath)
                for items in data:

                    print(f"""
                    ---------------------------------
                            Patients's Detail
                    ---------------------------------
                    Name: {items[1]}
                    Age: {items[2]}
                    Gender: {items[3].capitalize()}
                    Phone: {items[4]}
                    Illness: {items[5]}
                    Visited Date: {items[6]}
                    ---------------------------------
                    """)

            elif patient_menu_choice == 3:
                search_input = input("Search for your data: ")
                search_response = searchData(
                    file_path=patientFilePath, search_input=search_input)
                print("\nThe item you searched for is: ", search_response)

            elif patient_menu_choice == 4:
                search_input = input(
                    "Search for your data who you wanna update: ")
                updateData(file_path=patientFilePath,
                           search_input=search_input)

            elif patient_menu_choice == 5:
                search_input = input(
                    "Search for your data who you wanna delete: ")
                deleteData(file_path=patientFilePath,
                           search_input=search_input)

            if patient_menu_choice == 6:
                break

    elif main_menu_choice == 3:
        break
