import sqlite3


conn = sqlite3.connect("student.db")
cursor = conn.cursor()



cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
     rollno TEXT PRIMARY KEY,
     name TEXT,
     department TEXT,
     semester TEXT
)
""")


conn.commit()



#Admin Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    username TEXT PRIMARY KEY,
    password TEXT
)
""")


conn.commit()

#Default Admin
cursor.execute("SELECT * FROM admin")
admin = cursor.fetchone()

if admin is None:
   cursor.execute(
      "INSERT INTO admin (username,password)VALUES (?,?)",
      ("admin","1234")
   )

   conn.commit()

#Admin Login
print("\n=====ADMIN LOGIN=====")


username = input("Username:")
password = input("Password:")

cursor.execute(
   "SELECT * FROM admin WHERE username = ? AND password = ?",
   (username,password)
)


admin = cursor.fetchone()

if admin:
   print("\nLogin Successful!")
   print("\n===================================")
   print("           ADMIN DASHBOARD")
   print("===================================")
else:
   print("\nInvalid Username or Password!")
   conn.close()
   exit()   



while True:

    print("=====STUDENT MANAGEMENT SYSTEM=====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    
    Choice = input("Enter your choice:")
    #Add Student--------
    if Choice == "1":
        
        
        Rollno = input("Enter Roll Number:")
        Name = input("Enter Name:")
        Department = input("Enter Department:")
        Semester = input("Enter Semester:")
        
        cursor.execute("""
        INSERT INTO students(rollno,name,department,semester)
        VALUES(?,?,?,?)
        """,(Rollno,Name,Department,Semester))


        conn.commit()

        print("\nStudent added successfully!")

    #View Students--------    
    elif Choice == "2":


        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

       
       
        if len(students) == 0:
          print("\nNo Students Found.")


        else:
          print("\n=====STUDENT LIST=====")   

          for student in students:
            print("Roll Number:", student[0])
            print("Name:", student[1])
            print("Department:", student[2])
            print("Semester:", student[3])
            print("------------------------")

    #Search Student--------        
    elif Choice == "3":
      roll=input("Enter Roll Number to search:")

      cursor.execute(
        "SELECT * FROM students WHERE rollno = ?",
        (roll,)

      )

      student = cursor.fetchone()


      
      if student:
            print("\n=====STUDENT FOUND=====")
            print("Roll Number:", student[0])
            print("Name:", student[1])
            print("Department:", student[2])
            print("Semester:", student[3])


      else:      
         print("\nStudent not found.")        

    #update Student--------

    elif Choice == "4":

     rollno = input("Enter Roll Number to update:")


     cursor.execute(
        "SELECT * FROM students WHERE rollno = ?",
        (rollno,)


     )



     student = cursor.fetchone()

     if student:
        
  
         print("\n=====STUDENT FOUND=====")

         name = input("Enter New Name:")
         department = input("Enter new Department:")
         semester = input("Enter new Semester:")

         cursor.execute(
         """UPDATE students
         SET name = ?, department = ?, semester = ?
         WHERE rollno = ?
         """, (name, department, semester, rollno))

         conn.commit()
         

         print("\nStudent update successfully!")
     else:   
      print("Student not found.")


    #Delete Student--------
    elif Choice =="5":
      rollno = input("Enter Roll Number to Delete:")


      cursor.execute(
         "SELECT * FROM students WHERE rollno = ?",
         (rollno,)
      )

      student = cursor.fetchone()

      if student:
         cursor.execute(
            "DELETE FROM students WHERE rollno = ?",
            (rollno,)
         )

         conn.commit()

         print("\nStudent deleted successfully!")

      else:
         print("\nStudent not found.")   

    
          
    # Exit-----
    elif Choice == "6":    
     print("\nThank you!")
     conn.close()
     break 



    




   


