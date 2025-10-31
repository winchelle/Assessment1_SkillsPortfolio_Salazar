from tkinter import * 
import random 

# To create a window
root = Tk()
root.title("Task 2_Alexa tell me a joke")
root.geometry("550x300")
root.resizable(0, 0)

# Frame and label to add background color and title.
frame = Frame(root, width=550, height=300, bg="#3D405B")
frame.place(x=0, y=0)

title = Label(root, text="Tell me a Joke!", fg="#F4F1DE", bg="#3D405B", font=("Times New Roman", 30))
title.pack(pady = 10)


jokes = [ # List of jokes
    {"Joke": "Why did the chicken cross the road?", "Answer": "To get to the other side."},
    {"Joke": "What happens if you boil a clown?", "Answer": "You get a laughing stock."},
    {"Joke": "Why did the car get a flat tire?", "Answer": "Because there was a fork in the road!"},
    {"Joke": "How did the hipster burn his mouth?", "Answer": "He ate his pizza before it was cool."},
    {"Joke": "What did the janitor say when he jumped out of the closet?", "Answer": "SUPPLIES!!!!"},
    {"Joke": "Have you heard about the band 1023MB?", "Answer": "It's probably because they haven't got a gig yet…"},
    {"Joke": "Why does the golfer wear two pants?", "Answer": "Because he's afraid he might get a Hole-in-one."},
    {"Joke": "Why should you wear glasses to maths class?", "Answer": "Because it helps with division."},
    {"Joke": "Why does it take pirates so long to learn the alphabet?", "Answer": "Because they could spend years at C."},
    {"Joke": "Why did the woman go on the date with the mushroom?", "Answer": "Because he was a fun-ghi."},
    {"Joke": "Why do bananas never get lonely?", "Answer": "Because they hang out in bunches."},
    {"Joke": "What did the buffalo say when his kid went to college?", "Answer": "Bison."},
    {"Joke": "Why shouldn't you tell secrets in a cornfield?", "Answer": "Too many ears."},
    {"Joke": "What do you call someone who doesn't like carbs?", "Answer": "Lack-Toast Intolerant."},
    {"Joke": "Why did the can crusher quit his job?", "Answer": "Because it was soda pressing."},
    {"Joke": "Why did the birthday boy wrap himself in paper?", "Answer": "He wanted to live in the present."},
    {"Joke": "What does a house wear?", "Answer": "A dress."},
    {"Joke": "Why couldn't the toilet paper cross the road?", "Answer": "Because it got stuck in a crack."},
    {"Joke": "Why didn't the bike want to go anywhere?", "Answer": "Because it was two-tired!"},
    {"Joke": "Want to hear a pizza joke?", "Answer": "Nahhh, it's too cheesy!"},
    {"Joke": "Why are chemists great at solving problems?", "Answer": "Because they have all of the solutions!"},
    {"Joke": "Why is it impossible to starve in the desert?", "Answer": "Because of all the sand which is there!"},
    {"Joke": "What did the cheese say when it looked in the mirror?", "Answer": "Halloumi!"},
    {"Joke": "Why did the developer go broke?", "Answer": "Because he used up all his cache."},
    {"Joke": "Did you know that ants are the only animals that don't get sick?", "Answer": "It's true! It's because they have little antibodies."},
    {"Joke": "Why did the donut go to the dentist?", "Answer": "To get a filling."},
    {"Joke": "What do you call a bear with no teeth?", "Answer": "A gummy bear!"},
    {"Joke": "What does a vegan zombie like to eat?", "Answer": "Graaains."},
    {"Joke": "What do you call a dinosaur with only one eye?", "Answer": "A Do-you-think-he-saw-us!"},
    {"Joke": "Why should you never fall in love with a tennis player?", "Answer": "Because to them... love means NOTHING!"},
    {"Joke": "What did the full glass say to the empty glass?", "Answer": "You look drunk."},
    {"Joke": "What's a potato's favorite form of transportation?", "Answer": "The gravy train"},
    {"Joke": "What did one ocean say to the other?", "Answer": "Nothing, they just waved."},
    {"Joke": "What did the right eye say to the left eye?", "Answer": "Honestly, between you and me something smells."},
    {"Joke": "What do you call a dog that's been run over by a steamroller?", "Answer": "Spot!"},
    {"Joke": "What's the difference between a hippo and a zippo?", "Answer": "One's pretty heavy and the other's a little lighter"},
    {"Joke": "Why don't scientists trust atoms?", "Answer": "They make up everything."}
]

randomjokes = None # This will store the joke currently selected

entry = Entry(root, font=("Arial", 16), width= 20) # Entry box where user types their commands.
entry.pack(pady=10)

# Function for user input
def userinput():
    global randomjokes
    input = entry.get().strip().lower()

    if input == "alexa tell me a joke":
        # Pick a random joke from the jokes list
        randomjokes = random.choice(jokes)
        label1.config(text=f"Alexa: {randomjokes['Joke']}") # Display the joke to the user
    
    # when the user type why or what it will display the answer or punchline.
    elif input == "why":
        label1.config(text=f"Alexa: {randomjokes['Answer']}")
        
    elif input == "what":
        label1.config(text=f"Alexa: {randomjokes['Answer']}")
    
    # When the user type quit it will stop generating random jokes.
    elif input in ["quit"]:
        label1.config(text= "Goodbye! I hope I make you laugh.")

# Labels for Instructions, Alexa's response, and joikes.
label1 = Label(root, text= "", font=("Arial", 12, "italic"), bg="#3D405B", fg="#F2CC8F")
label1.pack(pady=10)

label2 = Label(root, text="Instruction: Type 'Alexa tell me a joke' to see the joke", bg="#3D405B", fg="#F2CC8F", font=("Arial", 11,))
label2.place(x=100, y=230)

label3 = Label(root, text= "Type 'why or what' to see the punchline.", bg="#3D405B", fg="#F2CC8F", font= ("Arial", 11,), )
label3.place(x=175, y=250)

label4 = Label(root, text= "Type 'quit' to say bye te Alexa.", bg="#3D405B", fg="#F2CC8F", font= ("Arial", 11,), )
label4.place(x=175, y=270)

# Button to submit the input
button = Button(root, text= "Enter", width=15, fg="#F4F1DE", bg="#E07A5F", font=("Arial", 12, "bold"), command= userinput)
button.pack(pady=10)

root.mainloop()