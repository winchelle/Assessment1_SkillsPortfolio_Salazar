# This task allows user to add, update, delete, see all records, and sort students
from tkinter import * # Import all functions for GUI

# Create the main window
root = Tk()
root.title("Task 3_Student Magament")
root.geometry("780x450")
root.resizable(0, 0)

# This frame shows the background color of the window.
frame = Frame(root, width=800, height=600, bg="#CABFAC")
frame.place(x=0, y=0)

# This create the title label
title = Label(root, text="Student Management System", fg="#33312E", bg="#CABFAC", font=("Times New Roman", 30, "bold"))
title.pack(pady = 10)

# Function to read student data from file
def studentdata():
    students = []
    
    try:
        with open("studentMarks.txt", "r") as file:
            lines = [line.strip() for line in file.readlines()]
            num = len(lines) // 4  # 4 lines per student

            for i in range(num):
                StudentName = lines[i*4]  # First line store the name
                StudentNo =  int(lines[i*4 + 1]) # Second line shows the student no
                Marks = list(map(int, lines[i*4 + 2].replace(',', ' ').split())) # Third line shows the marks 
                Overall = int(lines[i*4 + 3]) # Fourth line shows the overall percentage of the student

                students.append({
                    "Student Name": StudentName,
                    "Student No.": StudentNo,
                    "Marks": Marks,      
                    "Percentage": Overall
                })
    except FileNotFoundError:
        txtarea.insert("file not found!")
    return students

students = studentdata()

# Function to determine student rank based on percentage
def rank(Overall):
    if Overall >= 70:
        return("Congratulations! Rank A+")
    elif Overall >= 60:
        return("Rank B")
    elif Overall >= 50:
        return("Rank C")
    elif Overall >= 40:
        return("Rank D")
    else:
        return("Failed. Do better next time.")

txtarea = Text(root, fg="#33312E", bg="#E7E6E3", font=("Arial", 12, "bold"))
txtarea.place(x=20, y=160, height=263, width=510)

entry = Entry(root, bg="#E7E6E3", font=("Georgia", 15), width= 17)
entry.place(x=550, y=110)

# Function to display all student records
def allrecords():
    txtarea.delete("1.0", END)  # clear previous text
    students = studentdata()

    for y in students: #Shows student record
        txtarea.insert(END, f"Student Name: {y['Student Name']}\n")
        txtarea.insert(END, f"Student Code: {y['Student No.']}\n")
        txtarea.insert(END, f"Marks: {', '.join(map(str, y['Marks']))}\n")
        txtarea.insert(END, f"Overall Percentage: {y['Percentage']}\n")
        txtarea.insert(END, f"{rank(y['Percentage'])}\n\n") 

# Button to click to show all the records of the student.
button1 = Button(root, text="All Records", width=20, height=2, bg="#6B0C04", fg="#E7E6E3",
        font=("Arial", 12, "bold"), command= allrecords)
button1.place(x= 550, y= 160)

# Function to display individual student record based on search.
def indivrecords():
    search = entry.get().strip().lower()
    txtarea.delete("1.0", END)
    student = False
    
    for x in students: 
        if x['Student Name'].lower() == search: # If the student name match the search name then it will show the student record of that certain student.
            txtarea.insert(END, f"Student Name: {x['Student Name']}\n, Student Code: {x['Student No.']}\n, Marks: {x['Marks']}\n, Overall Percentage: {x['Percentage']}\n {rank(x ['Percentage'])}" )
            student = True
    if not student: # If not then it will display no student found.
        txtarea.insert(END, "No student found.")  

# Button to click when the user put the name of the student in entry. 
button2 = Button(root, text="Individual Records", width=20, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command= indivrecords)
button2.place(x= 550, y= 230)

# Function to display the student with the highest rank
def highrank():
    high = max(students, key=lambda x: x['Percentage']) # Store the dictionary of the student with the highest percentage
    txtarea.delete("1.0", END)
    
    # It will display the student record with highest marks.
    txtarea.insert(END, f"Student Name: {high['Student Name']}\n")
    txtarea.insert(END, f"Student Code: {high['Student No.']}\n")
    txtarea.insert(END, f"Marks: {', '.join(map(str, high['Marks']))}\n")
    txtarea.insert(END, f"Overall Percentage: {high['Percentage']}\n")
    txtarea.insert(END, f"{rank(high['Percentage'])}")

# Button to click when user wants to see the student with highest rank. 
button3 = Button(root, text="Highest Rank", width=20, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command= highrank)
button3.place(x= 550, y= 300)

# Function to display the student with the lowest rank
def lowrank():
    low = min(students, key=lambda x: x['Percentage']) # Store the dictionary of the student with the lowest percentage
    txtarea.delete("1.0", END)
    
    txtarea.insert(END, f"Student Name: {low['Student Name']}\n")
    txtarea.insert(END, f"Student Code: {low['Student No.']}\n")
    txtarea.insert(END, f"Marks: {', '.join(map(str, low['Marks']))}\n")
    txtarea.insert(END, f"Overall Percentage: {low['Percentage']}\n")
    txtarea.insert(END, f"{rank(low['Percentage'])}")

# Button to click when user wants to see the student with lowest rank. 
button4 = Button(root, text="Lowest Rank", width=20, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command=lowrank)
button4.place(x= 550, y= 370)

# Function to open a window for adding a new student record
def addstudent():
    window = Toplevel(root) # It tarts another window
    window.geometry("380x350")
    window.title("Add student file")
    
    frame2 = Frame(window, width=400, height=400, bg="#CABFAC")
    frame2.place(x=0, y=0)
    
    title = Label(window,text="New Student File", bg="#CABFAC", font=("Georgia", 20))
    title.place(x=80, y=20)
    
    label = Label(window,text="Student Name:", bg="#CABFAC", font=("Georgia", 12))
    label.place(x=10, y=80)
    entry = Entry(window, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    entry.place(x=150, y=80)
    
    label1 = Label(window,text="Student No.:", bg="#CABFAC", font=("Georgia", 12))
    label1.place(x=10, y=120)
    entry1 = Entry(window, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    entry1.place(x=150, y=120)
    
    label2 = Label(window,text="Marks:", bg="#CABFAC", font=("Georgia", 12))
    label2.place(x=10, y=160)
    entry2 = Entry(window, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    entry2.place(x=150, y=160)
    
    label3 = Label(window,text="Overall Average:", bg="#CABFAC",font=("Georgia", 12))
    label3.place(x=10, y=200)
    entry3 = Entry(window, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    entry3.place(x=150, y=200)
    
    def submit():
        studentname = entry.get().strip()
        studentno = entry1.get().strip()
        marks = entry2.get().strip()
        overall = entry3.get().strip()
        
        # It open the studentMarks.txt
        # Write the added student record to it actual file.
        with open("studentMarks.txt", "a") as file: 
            file.write(f"{studentname}\n")
            file.write(f"{studentno}\n")
            file.write(f"{marks}\n")
            file.write(f"{overall}\n")
        
        students.append({
        "Student Name": studentname,
        "Student No.": studentno,
        "Marks": list(map(int, marks.split())),
        "Percentage": int(overall)
        })
        
        #Shows the new student record in the text area.
        txtarea.insert(END, f"{studentname}\n")
        txtarea.insert(END, f"{marks}\n")
        txtarea.insert(END, f"{overall}\n")
        txtarea.insert(END, f"{rank(students[-1]['Percentage'])}")

        label4 = Label(window, text= "Student record added successfully!", fg="#3A3F5F", bg="#CABFAC", font=("Georgia", 12))
        label4.place(x=60, y=250)
        window.after(1500, window.destroy)  # Close window after 1.5 seconds
    
    # Button to click to submit the added student record. 
    button9 = Button(window, text="Submit", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
    font=("Arial", 12, "bold"), command= submit)
    button9.place(x= 130, y= 280)

# Button to click if the user wants to add new student record. 
button5 = Button(root, text="Add", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command= addstudent)
button5.place(x= 20, y= 100)

# Function to delete a student record based on search by name
def deletestudent():
    search = entry.get().strip().lower()
    txtarea.delete("1.0", END)
    found = False
    
    for x in students[:]:  # use a copy of the list to avoid iteration issues
        if x['Student Name'].lower() == search:
            students.remove(x)  # delete the student
            found = True
            
            with open("studentMarks.txt", "w") as file:
                for a in students:
                    file.write(f"{a['Student Name']}\n")
                    file.write(f"{a['Student No.']}\n")
                    file.write(f"{', '.join(map(str, a['Marks']))}\n")
                    file.write(f"{a['Percentage']}\n")
            
            txtarea.insert(END, f"Deleted Student Record:\n")
            txtarea.insert(END, f"Name: {x['Student Name']}\n")
            txtarea.insert(END, f"Code: {x['Student No.']}\n")                  
            txtarea.insert(END, f"Marks: {x['Marks']}\n")
            txtarea.insert(END, f"Overall: {x['Percentage']}%\n\n")
            txtarea.insert(END, "Student record deleted successfully.\n")
            break
        
# Button to click to enter when user wants to delete student file. 
button6 = Button(root, text="Delete", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command= deletestudent)
button6.place(x= 150, y= 100)

# Function to open a window for updating an existing student record
def updatewindow():
    updatewindow = Toplevel(root) # Create another window
    updatewindow.geometry("380x350")
    updatewindow.title("Update student file")
    students = studentdata()
    
    frame2 = Frame(updatewindow, width=400, height=400, bg="#CABFAC")
    frame2.place(x=0, y=0)
    
    title = Label(updatewindow,text="Update Student File", bg="#CABFAC", font=("Georgia", 20))
    title.place(x= 70, y=20)
    
    label4 = Label(updatewindow,text="Student Name:", bg="#CABFAC", font=("Georgia", 12))
    label4.place(x=10, y=80)
    studentname = Entry(updatewindow, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    studentname.place(x=150, y=80)
    
    label5 = Label(updatewindow,text=" New Marks:", bg="#CABFAC", font=("Georgia", 12))
    label5.place(x=10, y=120)
    newmarks = Entry(updatewindow, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    newmarks.place(x=150, y=120)
    
    label6 = Label(updatewindow,text="New Percentage:", bg="#CABFAC",font=("Georgia", 12))
    label6.place(x=10, y=160)
    newoverall = Entry(updatewindow, width=20, fg="#000000", bg="#E7E6E3", font=("Georgia", 12))
    newoverall.place(x=150, y=160)
    
    def update(): 
    #It gets the input of the user in the entry.
      newstudentname = studentname.get().strip()
      newMarks = newmarks.get().strip()
      newOverall = newoverall.get().strip()
    
    # Check the list of the student
      found = False
      for student in students:
        if student['Student Name'].lower() == newstudentname.lower():
            student['Marks'] = list(map(int, newMarks.split()))
            student['Percentage'] = int(newOverall)
            found = True
            break  # stop loop when student is found

    # Save updates to file only after the loop
      if found:
        with open("studentMarks.txt", "w") as file:
            for s in students:
                file.write(f"{s['Student Name']}\n")
                file.write(f"{s['Student No.']}\n")
                file.write(" ".join(map(str, s['Marks'])) + "\n")
                file.write(f"{s['Percentage']}\n")
            
        label4 = Label(updatewindow, text= "Student record updated successfully!", fg="#3A3F5F", bg="#CABFAC", font=("Georgia", 12))
        label4.place(x=60, y=220)
        updatewindow.after(1500, updatewindow.destroy)
        
    # Button to click to submit the updated student file.     
    button9 = Button(updatewindow, text="Submit", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
    font=("Arial", 12, "bold"), command= update)
    button9.place(x= 130, y= 250)

# Button to click to enter when user wants to update student file. 
button7 = Button(root, text="Update", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command=updatewindow)
button7.place(x= 280, y= 100)

# Function to sort and display student records based on percentage (ascending or descending)
def sortstudent():
    sort = entry.get().strip().lower()
    txtarea.delete("1.0", END)
    
    reverse = True if sort == "desc" else False
    sortedstudents = sorted(students, key=lambda x: x['Percentage'], reverse= reverse)

    for z in sortedstudents:
        txtarea.insert (END, f"{z['Student Name']}\n")
        txtarea.insert (END, f"Code: {z['Student No.']}\n")                   
        txtarea.insert (END, f"Marks: {z['Marks']}\n")
        txtarea.insert (END, f"Overall: {z['Percentage']}%\n\n")
        txtarea.insert (END, f"Rank: {rank(z['Percentage'])}\n\n")
                            
button8 = Button(root, text="Sort", width=11, height=2, bg="#6B0C04", fg="#E7E6E3", 
        font=("Arial", 12, "bold"), command= sortstudent)
button8.place(x= 410, y= 100)

root.mainloop()