import json


def getDoctorFileConfig():
    with open("config.json", "r") as file:
        config = json.load(file)
        doctorFileConfig = config.get("doctorFilePath")
        return doctorFileConfig


def getPatientFileConfig():
    with open("config.json", "r") as file:
        config = json.load(file)
        patientFileConfig = config.get("patientFilePath")
        return patientFileConfig


def getAllData(file_path):
    list_of_data = []
    with open(file_path, "r") as file:
        data = file.read()
        cleaned_data = data.split("\n")
        list_of_data = [items.split(",")
                        for items in cleaned_data if len(items) > 5]
        return list_of_data


def searchData(file_path, search_input):
    data = getAllData(file_path=file_path)
    search = search_input.lower()
    for items in data:
        for item in items:
            if item.lower() in search:
                return item
    return None


def updateData(file_path, search_input):

    search_result = searchData(file_path, search_input)
    print("The item you will be updating is of: ", search_result)

    if file_path == "doctor.txt":
        update_menu = """
                    Choose what you wanna update:
                    1. Name
                    2. Age
                    3. Gender
                    4. Phone
                    5. specialization
                    6. shift

                    """
        print(update_menu)

        data = getAllData(file_path=file_path)

        for items in data:

            if any(search_result in items for items in data):
                doc_choice = int(input("Enter your choice to update: "))
                doc_input = input("Enter new value: ")

                if doc_choice == 1:
                    items[1] = doc_input
                elif doc_choice == 2:
                    items[2] = doc_input
                elif doc_choice == 3:
                    items[3] = doc_input
                elif doc_choice == 4:
                    items[4] = doc_input
                elif doc_choice == 5:
                    items[5] = doc_input
                elif doc_choice == 6:
                    items[6] = doc_input
                else:
                    print("\nInvalid Input")

                with open(file_path, "w") as file:
                    for items in data:
                        file.write(",".join(items) + "\n")
                print("\n Data Updated Successfully")
                return

        print("\n No Data found")

    elif file_path == "patient.txt":
        update_menu = """
                    Choose what you wanna update:
                    1. Name
                    2. Age
                    3. Gender
                    4. Phone
                    5. Illness
                    6. Visit Date

                    """
        print(update_menu)

        data = getAllData(file_path=file_path)

        for items in data:

            if any(search_result in items for items in data):
                pat_choice = int(input("Enter your choice to update: "))
                pat_input = input("Enter new value: ")

                if pat_choice == 1:
                    items[1] = pat_input
                elif pat_choice == 2:
                    items[2] = pat_input
                elif pat_choice == 3:
                    items[3] = pat_input
                elif pat_choice == 4:
                    items[4] = pat_input
                elif pat_choice == 5:
                    items[5] = pat_input
                elif pat_choice == 6:
                    items[6] = pat_input
                else:
                    print("\nInvalid Input")

                with open(file_path, "w") as file:
                    for items in data:
                        file.write(",".join(items) + "\n")
                print("\n Data Updated Successfully")
                return

        print("\n No Data found")


def deleteData(file_path, search_input):
    try:
        search_result = searchData(file_path, search_input)
        print("The item you will be deleting is : ", search_result)

        data = getAllData(file_path=file_path)

        for items in data:
            # ***TODO*** if any(search_result.lower() in items for items in data): lower is showing error look this
            if any(search_result in items for items in data):
                confirmation = input(
                    "Are you sure of deleting this data?(Yes/No): ")

                if confirmation.lower() == "no":
                    print("Deletion Cancelled")
                    return
                else:
                    data.remove(items)
                    print("Deletion Successfull")

            with open(file_path, "w") as file:
                for items in data:
                    file.write(",".join(items) + "\n")

    except Exception as e:
        print("Something Went Wrong", e)
