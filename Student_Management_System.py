print("PROJECT : STUDENT MANAGEMENT SYSTEM")
students = [] 
def add_student():
   try:
       student_id = int(input("Enter ID: "))
   except ValueError:
      print("Invalid ID")
      return 
   try:
       student_age = int(input("Enter Age: "))     
   except ValueError:
         print("Invalid Age")
         return
   student_name = input("Enter Name: ").strip()
   if student_name == "":
         print("Name cannot be empty")
         return
   student_course = input("Enter Course: ").strip()
   if student_course == "":
      print("Course cannot be empty")
      return
   for student in students:
      if student_id == student["id"]:
         print("ID already exists")
         return         
   student = {
       "id":student_id,
       "name":student_name,
           "age":student_age,
             "course":student_course
} 
   students.append(student)
   print("student Added Successfully")
def view_students():
     if len(students) == 0:
        print("No Students Found")
        return
     for student in students:
       print("ID:",student["id"])
       print("Name:",student["name"])
       print("Age:",student["age"]) 
       print("Course:",student["course"])
def search_students():
     try:
      search_id = int(input("Enter ID: "))
     except ValueError:
        print("Invalid ID")
        return
     found = False
     for student in students:
       if search_id == student["id"]: 
        found = True
        print("Student Found") 
        print("ID:",student["id"]) 
        print("Name:",student["name"])
        print("Age:",student["age"]) 
        print("Course:",student["course"])
        break 
     if found == False: 
      print("Student Not Found") 
def update_students():
    try: 
     student_id = int(input("Enter ID to Update: "))
    except ValueError:
      print("Invalid ID")
      return  
    found = False
    for student in students:
       if student_id == student["id"]: 
        found = True
        print("Student Found")
        try:
         new_id = int(input("Enter New ID: "))
        except ValueError:
           print("Invalid ID")
           return
        for s in students:
         if s["id"] == new_id and s["id"] != student_id:
          print("ID already exists")
          return
        new_name = input("Enter New Name: ").strip()
        if new_name == "":
           print("Name cannot be empty")
           return 
        try: 
         new_age = int(input("Enter New Age: "))
        except ValueError:
           print("Invalid Age")
           return
        new_course = input("Enter New Course: ").strip()
        if new_course == "":
           print("Course cannot be empty")
           return 
        student.update({"id":new_id}) 
        student.update({"name":new_name}) 
        student.update({"age":new_age}) 
        student.update({"course":new_course}) 
        print("Student Updated Successfully") 
        print() 
        print("ID:",student["id"]) 
        print("Name:",student["name"]) 
        print("Age:",student["age"]) 
        print("Course:",student["course"]) 
        break 
    if found == False: 
     print("Student Not Found") 
def delete_students(): 
      try:
       delete_id = int(input("Enter ID to Delete: "))
      except ValueError:
         print("Invalid ID")
         return 
      found = False 
      for student in students: 
        if delete_id == student["id"]: 
          found = True 
          print("Student Found") 
          students.remove(student) 
          print("Student Deleted Successfully") 
          break 
      if found == False: 
       print("Student Not Found") 
def total_students(): 
      print("Total Students:",len(students))
def save_data(): 
      if len(students) == 0:
         print("No Students To Save")
         return
      with open("student_record.txt","w") as file:
         for student in students: 
          line = f'{student["id"]},{student["name"]},{student["age"]},{student["course"]}'
          file.write(line + "\n") 
      print("Saved Successfully")  
def load_data():
      students.clear() 
      try: 
        with open("student_record.txt","r") as file: 
          for line in file: 
            data = line.strip().split(",") 
            student = {
               "id": int(data[0]),
               "name": data[1],
               "age": int(data[2]),
               "course": data[3] 
            } 
            students.append(student) 
        if len(students) == 0:
               print("No Students Found In File")
        else:      
             print("Loaded Successfully") 
      except FileNotFoundError: 
        print("This File is not Found") 
while True: 
       print("MENU") 
       print("1. Add Student")
       print("2. View Students")
       print("3. Search Students")
       print("4. Update Students") 
       print("5. Delete Students")
       print("6. Total Students")
       print("7. Save Data") 
       print("8. Load Data") 
       print("9. Exit")
       choice = input("Enter choice: ")
       if choice == "1":
        add_student()
       elif choice == "2":
        view_students()
       elif choice == "3":
        search_students()
       elif choice == "4":
        update_students()
       elif choice == "5":
        delete_students() 
       elif choice == "6":
        total_students()
       elif choice == "7": 
        save_data()
       elif choice == "8":
        load_data()
       elif choice == "9":
        print("Exit")
        break
       else:
          print("Invalid choice")
     
     