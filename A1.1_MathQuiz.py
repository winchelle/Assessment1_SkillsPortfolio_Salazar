from tkinter import * # Import all functions for GUI
import random # Import random module for generating numbers

root = Tk()
root.title("Task 1_Math Quiz")
root.geometry("450x450")
root.resizable(0, 0)

score = 0
attempt = 1
count = 0
maxquiz = 10

# Function to select difficulty level
def difficultylevel():
    global score, count
    score = 0
    count = 0
    # Clear Window
    for screen in root.winfo_children():
        screen.destroy()

    # Frame and title
    frame = Frame(root, width=450, height=450, bg="#dde4ff")
    frame.place(x=1, y=5)
        
    label = Label(root, text="Mathelectual!", fg="#2b5173", bg="#dde4ff", font=("Fixedsys", 35)) # Title label
    label.pack(pady=20)
        
    # Level buttons
    Button(root, text="Easy", width=20, height=2, bg="#f6fec6", fg="#2b5173", font=("Arial", 12, "bold"),
           command=lambda: quiz("Easy")).pack(pady=15)
        
    Button(root, text="Moderate", width=20, height=2, bg="#fced8d", fg="#2b5173", font=("Arial", 12, "bold"),
           command=lambda: quiz("Moderate")).pack(pady=15)
        
    Button(root, text="Advanced", width=20, height=2, bg="#e4cd7e", fg="#2b5173", font=("Arial", 12, "bold"),
           command=lambda: quiz("Advanced")).pack(pady=15)

# Generates random numbers for each level.
# When the user click any level it will change the background color.
# Function for quiz questions.
#===================================================================
def quiz(level):
    global score, attempt, count
    for screen in root.winfo_children(): # Clear Window
        screen.destroy()
        
    if count >= maxquiz: # When the item reached the max value then it will run the endquiz.
        endquiz()
        return
    
    # Frame for background and label for title, level and number of question.
    frame = Frame(root, width=450, height=450, bg="#e4cd7e")
    frame.place(x=1, y=5)
        
    label1 = Label(root, text="Mathelectual!", fg="#2b5173", bg="#e4cd7e", font=("Fixedsys", 35))
    label1.pack(pady=5)
        
    label2 = Label(root, text=f"{level} Mode - Question {count+1}/{maxquiz}", fg="#2b5173", bg="#e4cd7e", font=("Arial", 20))
    label2.pack(pady=5)
    
     # Generate numbers based on level
    if level == "Easy": # If the user choose Easy it will only generate two 1 digit number. 1, 1
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
    elif level == "Moderate": # If the user choose Moderate it will generate two 2 digit numbers. 24, 38
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99)
    else: # If the user choose Advanced it will generate two 4 digit numbers. 2357, 1500
        num1 = random.randint(1000, 9999)
        num2 = random.randint(1000, 9999)

    # Generates what operation will use, either add or sub.
    operation = random.choice(["+", "-"])
    if operation == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2
        
    # It will display the generate numbers and operations on the screen (equations).
    equations = f"{num1} {operation} {num2}" 
    label3 = Label(root, text= equations, fg="#2b5173", bg= "#e4cd7e", font=("Arial", 28, "bold"))
    label3.pack(pady=5)
    
    entry = Entry(root, width=15, fg="#2b5173", bg="white", font=("Arial", 15, "bold")) #
    entry.pack(pady=5)
    
    # Label for the verify answer
    label4 = Label(root, text= "", bg= "#e4cd7e", font=("Arial", 12, "bold"))
    label4.pack(pady=5)
    
    # Label for score
    label5 = Label(root, text=f"Score: {score}", fg="#2b5173", bg= "#e4cd7e", font=("Arial", 15, "bold"))
    label5.pack(pady=10)
    
    # Function to check the answer of the user.
    def verifyanswers():
        global score, attempt, count
        checkanswer = int(entry.get()) # Get answer from entry.
        
        if checkanswer == answer: # Correct answer
            if attempt == 1:
                score += 10
                label4.config(text= "Congratulations! Your answer is correct.", fg= "#0c6831")
            else:
                score += 5
                label4.config(text= "Congratulations! You got it on your second try.", fg= "#0c6831")
            attempt = 1
            count += 1

        else:
            if attempt == 1: # Wrong answer
                label4.config(text= "Try one more.", fg= "#891a0d")
                attempt += 1
            else:
                label4.config(text= f"The correct answer is {answer}, Better luck next time.", fg= "#891a0d")
                attempt = 1
                count += 1
        
        label5.config(text=f"Score: {score}") # Update the score level
    
    # Button to check the answer of the user.
    Button(root, text="Submit", width= 15, font=("Arial", 12, "bold"), bg= "#f6fec6", fg= "#2b5173", 
        command=verifyanswers).pack(pady=5)
    
    # Button to go to the next question.  
    Button(root, text="Next Question", width= 15, bg= "#fced8d", fg= "#2b5173", font=("Arial", 12, "bold"),
        command=lambda: quiz(level)).pack(pady=5)

# Function to determine the rank of the user base on their score.   
def rank(score):
    if score >= 90:
        return("Congrats you got an A+")
    elif score >= 80:
        return("Congrats you got an A")
    elif score >= 70:
        return("Congrats you got a B")
    elif score >= 60:
        return("You got C")
    else:
        return("You failed.")

# FUnction to end quiz and show the rank.
def endquiz():
    global score
    for screen in root.winfo_children():
        screen.destroy()
    
    frame = Frame(root, width=450, height=450, bg="#dde4ff")
    frame.place(x=1, y=5)    
    
    # Display the final score, rank, and quiz over.
    label6 = Label(root, text="Quiz Over!", fg="#2b5173", bg= "#dde4ff", font=("Fixedsys", 35))
    label6.pack(pady=20)
    label7 = Label(root, text=f"Final Score: {score}", fg="#2b5173", bg= "#dde4ff", font=("Arial", 20))
    label7.pack(pady=10)
    
    finalscore = rank(score)
    label8 = Label(root, text=f"{finalscore}", fg="#2b5173", bg= "#dde4ff", font=("Arial", 15))
    label8.pack(pady=10)
    
    # Button to go back to the difficulty level.
    Button(root, text="Home", width=15, bg="#2b5173", fg="white", font=("Arial", 12, "bold"),
        command=difficultylevel).pack(pady=20)
        
difficultylevel()
root.mainloop() # To run the code
