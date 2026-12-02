# importing tkinter with tk as its alias
import tkinter as tk

# importing ttk, to use Themed widgets such as ProgressBar
from tkinter import ttk

# importing the question bank dictionary file
import questionBank as qB

currentQuestion = 0
totalQuestions = 5

# create the main application window, app is a variable name
app = tk.Tk()

# set the window title
app.title("QuizzNaija")

# set the dimensions (width x height in pixels)
app.geometry("900x700")
app.configure(bg="#f4f6fb")

# WELCOME FRAME #

welcomeFrame = tk.Frame(
    app, padx=30, pady=30, relief="flat", bg="#FAFAFA"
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
    quizFrame.pack(pady=200)
    feedback.pack_forget()
    load_question()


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
quizFrame = tk.Frame(app, bg="#FAFAFA", padx=20, pady=20)
quizFrame.pack_forget()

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
practice = tk.StringVar()
optionOne = tk.Radiobutton(
    quizFrame,
    variable=practice,
    text="",
    value="",
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionOne.pack(anchor="w")  # aligns the widget displayed to the left

optionTwo = tk.Radiobutton(
    quizFrame,
    variable=practice,
    text="",
    value="",
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionTwo.pack(anchor="w")

optionThree = tk.Radiobutton(
    quizFrame,
    variable=practice,
    text="",
    value="",
    font=("Arial", 10, "normal"),
    fg="#000000",
    bg="#FAFAFA",
)
optionThree.pack(anchor="w")

optionFour = tk.Radiobutton(
    quizFrame,
    variable=practice,
    text="",
    value="",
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
    feedback.pack_forget()
    if currentQuestion < totalQuestions:
        practice.set("")  # refresh the selected option
        questionData = qB.questions[currentQuestion]  # first question dict
        questionHead.configure(text=questionData["question"])

        for q in range(4):
            optionWidgets[q].configure(
                text=questionData["options"][q],
                value=questionData["options"][q],
                state="normal",
            )
        progressBar.configure(value=calculate_progress())
    else:
        return


# NEXT QUESTION
def next_question():
    global answered
    global currentQuestion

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
    resultFrame.pack(pady=200)

    scoreLabel.configure(text=f"Your Score: {score}/5")
    percentageLabel.configure(text=f"Percentage: {score_percentage()}%")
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
    font=("Arial", 12, "normal"),
    bg="#FAFAFA",
    fg="#000000",
)


answered = False
score = 0


# CHECK ANSWER
def check_answer():
    global answered
    global score

    if answered:
        return

    selectedOption = practice.get()
    correctAnswer = qB.questions[currentQuestion]["answer"]

    feedback.pack(pady=5)

    if selectedOption == "":
        feedback.config(text="Please select an answer.", fg="#FF0000")
        return
    elif selectedOption == correctAnswer:
        feedback.config(text="Correct!", fg="#139707")
        answered = True
        score += 1
    else:
        feedback.config(
            text=f"Incorrect, the correct answer is {correctAnswer}", fg="#FF0000"
        )
        answered = True

    for option in optionWidgets:
        option.configure(state="disabled")

    if currentQuestion == totalQuestions - 1:
        checkAnswer.configure(command=finish_quiz, text="Finish")
    else:
        checkAnswer.configure(command=next_question, text="Next")


# SUBMIT BUTTON
checkAnswer = tk.Button(
    quizFrame,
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

resultFrame = tk.Frame(app, bg="#FAFAFA", padx=30, pady=30)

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

    practice.set("")
    progressBar.configure(value=0)
    checkAnswer.configure(command=check_answer, text="Submit")

    resultFrame.pack_forget()
    welcomeFrame.pack(pady=200)


tryAgain = tk.Button(
    resultFrame,
    text="Try Again",
    fg="#000000",
    bg="#008751",
    activebackground="#006B40",
    activeforeground="#FFFFFF",
    relief="raised",
    cursor="hand2",
    command=restart_quiz,
    padx=5,
    pady=5,
)
tryAgain.pack(side="bottom")

# start the application window
app.mainloop()