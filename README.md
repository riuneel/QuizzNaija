# QuizzNaija – Nigerian Quiz Application

# About the Project
QuizzNaija is a simple interactive quiz application developed using Python and Tkinter. It tests users' knowledge of Nigeria through a series of multiple-choice questions.

The application provides instant feedback, tracks users' scores, displays quiz progress, and presents a final result with a personalised message based on the user's performance. It also allows users to restart the quiz and attempt it again.

## Features
- **Welcome Screen:** Introduces users to the application before starting the quiz.
- **Notebook Tab:** Hosts the quiz application inside a dedicated tab.
- **Multiple-Choice Questions:** Presents five questions about Nigeria, each with four answer options.
- **Answer Validation:** Requires users to select an option before submitting an answer.
- **Instant Feedback:** Informs users whether their selected answer is correct or incorrect. For incorrect answers, the correct answer is displayed.
- **Score Tracking:** Automatically calculates the user's score based on correct answers.
- **Progress Bar:** Displays the user's progress throughout the quiz, advancing after each answered question.
- **Answer Locking:** Prevents users from changing their selected answers after submission.
- **Results Screen:** Displays the final score, percentage, and a personalised performance message.
- **Multi-Purpose Action Button:** Changes its function from Submit to Next, Finish, and Restart as the quiz progresses.
- **Restart Functionality:** Resets the quiz, score, selected answer, and progress bar, allowing users to attempt it again.

## Technologies Used
- **Python 3** – Main programming language.
- **Tkinter** – Used to create the graphical user interface (GUI).
- **ttk** – Used for the Notebook tab and themed progress bar.
- **Git and GitHub** – Version control and project hosting.

## Project Structure
QuizzNaija/
main.py
questionBank.py
README.md

## File Description
- **main.py** - Contains the main application logic, GUI components, question navigation, answer validation, scoring system, progress tracking, and results screen.
- **questionBank.py** - Stores the quiz questions, answer options, and correct answers.
- **README.md** - Provides information about the project and instructions for running it.

## Requirements
To run this application, you need:
- Python 3 installed on your computer.
- Tkinter (usually included with standard Python installations).

No additional third-party Python packages are required.

## How to Run the Application
1. Clone or download this repository.
2. Open the project folder in your preferred code editor or terminal.
3. Ensure that `main.py` and `questionBank.py` are in the same directory.
4. Run the following command in your terminal: python main.py
The QuizzNaija application window will open.

## How to Play
1. Launch the application.
2. Click **Start Quiz** to begin.
3. Read each question and select one of the four available options.
4. Click **Submit** to check your answer.
5. View the feedback provided.
6. Click **Next** to proceed to the following question.
7. On the final question, click **Finish** to view your results.
8. Click **Restart** to reset the quiz and attempt it again.

## Scoring System
- Each correct answer earns **1 point**.
- Incorrect answers earn **0 points**.
- The maximum possible score is **5 points**.
- The final percentage is calculated using:

**Percentage = (Score / Total Questions) × 100**

## Developed By
Rabiu Nabeel for NIIT PYTHON