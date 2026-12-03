# importing tkinter with tk as its alias
import tkinter as tk

# importing ttk, to use Themed widgets such as ProgressBar
from tkinter import ttk

# importing the question bank dictionary file
import questionBank as qB

# importing messagebox
from tkinter import messagebox

currentQuestion = 0
totalQuestions = 5

# create the main application window, app is a variable name
app = tk.Tk()

# set the window title
app.title("QuizzNaija")

# set the dimensions (width x height in pixels)
app.geometry("800x750")
app.configure(bg="#f4f6fb")

#notebook widget
notebook = ttk.Notebook(app)
notebook.pack(fill="both", expand=True)

# tab frame, child of the Notebook
main = ttk.Frame(notebook)

# registering the frame, with the tab title "QuizzNaija"
notebook.add(main, text="QuizzNaija")

# WELCOME FRAME #

welcomeFrame = tk.Frame(
    main, padx=30, pady=30, relief="flat", bg="#FAFAFA"
)  # a tkinter frame inside the main window
welcomeFrame.pack(pady=200)  # to display the frame and to make it centered

header = tk.Label(
    welcomeFrame,
    text="QuizzNaija.",
    font=("Arial", 20, "bold"),
    fg="#008751",
    bg="#FAFAFA",
)
header.pack()

subheader = tk.Label(
    welcomeFrame,
    text="Think you know Nigeria? Prove it!",
    font=("Arial", 14, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
subheader.pack(pady=8)


def start_quiz():
    welcomeFrame.pack_forget()
    quizFrame.pack(pady=(150,10))
    load_question()
    actionFrame.pack()


# .Button() is a button widget, command= connects a function, to a widget's supported action
quizButton = tk.Button(
    welcomeFrame,
    text="Start Quiz",
    command=start_quiz,
    font=("Arial", 12, "bold"),
    bg="#008751",  # backgroundcolor
    fg="#FFFFFF",  # foregroundcolor / textcolor
    activebackground="#006B40",  # background color when clicked
    activeforeground="#FFFFFF",  # text color when clicked
    padx=20,  # horizontal inner padding
    pady=10,  # vertical inner padding
    relief="raised",  # border appearance
    cursor="hand2",  # mouse pointer
)
quizButton.pack(pady=35)

# STYLING
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Quiz.Horizontal.TProgressbar",
    troughcolor="#E5E7EB",
    background="#008751",
    thickness=6,
    borderwidth=0,
)

# QUIZ FRAME #
quizFrame = tk.Frame(main, bg="#FAFAFA", padx=15, pady=15)
quizFrame.pack_forget()

# ACTION FRAME
actionFrame = tk.Frame(main, bg="#DBDAD6")

# PROGRESS BAR
progressBar = ttk.Progressbar(
    quizFrame,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100,
    style="Quiz.Horizontal.TProgressbar",
)
progressBar.pack(side="bottom", pady=5)

# QUESTION HEADING
questionHead = tk.Label(
    quizFrame,
    text="",
    font=("Arial", 16, "bold"),
    bg="#FAFAFA",
    pady=5,
)
questionHead.pack()

# STORING THE OPTIONS
correctOption = tk.IntVar(value=-1)
optionOne = tk.Radiobutton(
    quizFrame,
    variable=correctOption,
    text="",
    value=0,
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionOne.pack(anchor="w")  # aligns the widget displayed to the left

optionTwo = tk.Radiobutton(
    quizFrame,
    variable=correctOption,
    text="",
    value=1,
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionTwo.pack(anchor="w")

optionThree = tk.Radiobutton(
    quizFrame,
    variable=correctOption,
    text="",
    value=2,
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionThree.pack(anchor="w")

optionFour = tk.Radiobutton(
    quizFrame,
    variable=correctOption,
    text="",
    value=3,
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionFour.pack(anchor="w")


# options list of all the radiobuttons
optionWidgets = [optionOne, optionTwo, optionThree, optionFour]


# PROGRESS
def calculate_progress():
    percentage = ((currentQuestion + 1) / totalQuestions) * 100
    return percentage


# LOAD QUESTIONS
def load_question():
    feedback.config(text="")
    if currentQuestion < totalQuestions:
        correctOption.set(-1)  # refresh the selected option
        questionData = qB.questions[currentQuestion]  # first question dict
        questionHead.configure(
            text=f"Question {currentQuestion + 1} of {totalQuestions}\n"
            f"{questionData['question']}"
        )

        for q in range(4):
            optionWidgets[q].configure(
                text=questionData["options"][q],
                value=q,
                state="normal",
            )
    else:
        return


# NEXT QUESTION
def next_question():
    global answered, currentQuestion

    currentQuestion += 1
    answered = False
    load_question()
    checkAnswer.configure(command=check_answer, text="Submit")


# SCORE PERCENT
def score_percentage():
    percent = (score / totalQuestions) * 100
    return percent


# FINISH QUIZ
def finish_quiz():
    quizFrame.pack_forget()
    actionFrame.pack_forget()
    resultFrame.pack(pady=(150,10))
    actionFrame.pack()

    scoreLabel.configure(text=f"Your Score: {score}/{totalQuestions}")
    percentageLabel.configure(text=f"Percentage: {score_percentage():.0f}%")
    checkAnswer.configure(command=restart_quiz, text="Restart")
    display_message()


# DISPLAY MESSAGE
def display_message():

    if score == 5:
        message = "Senior man! You be true Naija pikin, You are officially invited to the next owambe go and buy your aso ebi now."
    elif score >= 3:
        message = "Omo Naija! E no bad. You get a takeaway plate of smoky Jollof and  cold pepsi, just don't ask for extra meat!"
    else:
        message = "You sure sey you be Naija Pikin? na Garri you go drink."

    messageLabel.configure(text=message)
    messageBox.pack(pady=10, fill="both")


# FEEDBACK
feedback = tk.Label(
    quizFrame,
    text="",
    font=("Arial", 12, "normal"),
    bg="#FAFAFA",
    fg="#000000",
)
feedback.pack(pady=5)


answered = False
score = 0


# CHECK ANSWER
def check_answer():
    global answered, score

    if answered:
        return

    selectedOption = correctOption.get()
    correctAnswer = qB.questions[currentQuestion]["answer"]
    correctText = qB.questions[currentQuestion]["options"][correctAnswer]

    if selectedOption == -1:
        messagebox.showinfo(
            "No Answer Selected", "Please select an answer before continuing."
        )
        return
    elif selectedOption == correctAnswer:
        feedback.config(text="Correct!", fg="#139707")
        answered = True
        progressBar.configure(value=calculate_progress())
        score += 1
    else:
        feedback.config(
            text=f"Incorrect, the correct answer is {correctText}", fg="#FF0000"
        )
        answered = True
        progressBar.configure(value=calculate_progress())

    for option in optionWidgets:
        option.configure(state="disabled")

    if currentQuestion == totalQuestions - 1:
        checkAnswer.configure(command=finish_quiz, text="Finish")
    else:
        checkAnswer.configure(command=next_question, text="Next")


# SUBMIT BUTTON
checkAnswer = tk.Button(
    actionFrame,
    text="Submit",
    font=("Arial", 12, "normal"),
    command=check_answer,
    bg="#008751",
    activebackground="#006B40",
    activeforeground="white",
    relief="raised",
    cursor="hand2",
    padx=5,
    pady=5,
)
checkAnswer.pack(pady=10)

resultFrame = tk.Frame(main, bg="#FAFAFA", padx=30, pady=30)

resultHead = tk.Label(
    resultFrame,
    text="Quiz COMPLETED!",
    font=("Arial", 20, "bold"),
    fg="#008751",
    bg="#FAFAFA",
)
resultHead.pack()

resultSubheader = tk.Label(
    resultFrame,
    text="Your QuizzNaija results",
    font=("Arial", 14, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
resultSubheader.pack(pady=8)

scoreLabel = tk.Label(
    resultFrame,
    text="",
    font=("Arial", 12),
    fg="#008721",
    bg="#FAFAFA",
)
scoreLabel.pack(pady=4)

percentageLabel = tk.Label(
    resultFrame,
    text="",
    font=("Arial", 12),
    fg="#008721",
    bg="#FAFAFA",
)
percentageLabel.pack(pady=4)

messageBox = tk.Frame(resultFrame, bg="#008751")
messageLabel = tk.Label(
    messageBox,
    text="",
    fg="white",
    font=("Arial", 12),
    bg="#008751",
    wraplength=500,
    justify="center",
)
messageLabel.pack()


# RESTARTING THE QUIZ
def restart_quiz():
    global currentQuestion
    global score
    global answered

    currentQuestion = 0
    score = 0
    answered = False

    correctOption.set(-1)
    progressBar.configure(value=0)
    checkAnswer.configure(command=check_answer, text="Submit")

    resultFrame.pack_forget()
    actionFrame.pack_forget()
    quizFrame.pack(pady=(150,10))
    load_question()
    actionFrame.pack()


# start the application window
app.mainloop()
