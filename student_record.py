import csv
import random

input_file = "student_list.csv"
output_file = "student_records.csv"

def manual_entry():
    Student_Name = input("Enter Student Name: ")
    Roll_Number = input("Enter Roll Number: ")
    Section = input("Enter Section: ")

    Marks = []
    for i in range(5):
        mark = int(input(f"Enter marks for subject {i+1}: "))
        Marks.append(mark)

    Total_Marks = sum(Marks)
    Average_Marks = Total_Marks / len(Marks)

    result = "Pass"
    if any(mark < 35 for mark in Marks):
        result = "Fail"

    if Average_Marks >= 90:
        Grade = "O"
    elif Average_Marks >= 75:
        Grade = "A"
    elif Average_Marks >= 60:
        Grade = "B"
    elif Average_Marks >= 45:
        Grade = "C"
    elif Average_Marks >= 35:
        Grade = "D"
    else:
        Grade = "F"

    with open(output_file, mode='a', newline='') as outfile:
        writer = csv.writer(outfile)
        if outfile.tell() == 0:
            writer.writerow([
                "Student_Name", "Roll_Number", "Section",
                "Marks", "Total_Marks", "Average_Marks", "Result", "Grade"
            ])
        writer.writerow([Student_Name, Roll_Number, Section, Marks, Total_Marks, Average_Marks, result, Grade])


def auto_generate():
    with open(input_file, mode='r') as infile, open(output_file, mode='a', newline='') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        next(reader)  # Skip input CSV header

        if outfile.tell() == 0:
            writer.writerow([
                "Student_Name", "Roll_Number", "Section",
                "Marks", "Total_Marks", "Average_Marks", "Result", "Grade"
            ])

        for row in reader:
            Student_Name, Roll_Number, Section = row

            # ✅ Generate random marks for each student
            Marks = [random.randint(30, 100) for _ in range(5)]
            Total_Marks = sum(Marks)
            Average_Marks = Total_Marks / len(Marks)

            # Pass or Fail
            result = "Pass"
            if any(mark < 35 for mark in Marks):
                result = "Fail"

            # Grade calculation
            if Average_Marks >= 90:
                Grade = "O"
            elif Average_Marks >= 75:
                Grade = "A"
            elif Average_Marks >= 60:
                Grade = "B"
            elif Average_Marks >= 45:
                Grade = "C"
            elif Average_Marks >= 35:
                Grade = "D"
            else:
                Grade = "F"

            # ✅ Write each student's record inside the loop
            writer.writerow([Student_Name, Roll_Number, Section, Marks, Total_Marks, Average_Marks, result, Grade])


def search_student():
    roll_number_to_search = input("Enter Roll Number to Search: ")
    file = open('student_records.csv', 'r')
    reader = csv.reader(file)
    header = next(reader)
    found = False
    for row in reader:
        Student_Name, Roll_Number, Section, Marks, Total_Marks, Average_Marks, Result, Grade = row
        if Roll_Number == roll_number_to_search:
            print(f"Student Found: {row}")
            found = True
            break
    if not found:
        print("Student with the given Roll Number not found.")
    file.close()


# ---------------------- MENU ----------------------
while True:
    print("### Student Marks Management System ###")
    print("1. Manual Entry")
    print("2. Auto Mode")
    print("3. Search by Roll Number")
    print("4. Exit")
    choice = input("Enter your choice (1/2/3/4): ")

    if choice == '1':
        manual_entry()
    elif choice == '2':
        auto_generate()
    elif choice == '3':
        search_student()
    elif choice == '4':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.\n")
