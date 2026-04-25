📌 Introduction
The Number Guessing Game is a simple Python-based application in which the computer generates a random number within a given range, and the user attempts to guess that number. The program provides hints such as “Too High” or “Too Low” to guide the user toward the correct answer.

🎯 Objective
The objective of this project is to:


Understand the use of random numbers in Python
Practice conditional statements and loops
Improve problem-solving and logical thinking skills
Build an interactive console/GUI-based application
⚙️ Features
Generates a random number between 1 and 100
Accepts user input for guesses
Provides hints (Too High / Too Low)
Counts the number of attempts
Displays success message when guessed correctly
(Optional) GUI interface using Tkinter
🛠️ Technologies Used
Python 3
Random module
Tkinter (for graphical interface, if used)
🧠 Working Principle
The program generates a random number using the random module.
The user is asked to guess the number.
The program checks the guess:
If the guess is lower → “Too Low”
If the guess is higher → “Too Hig
If the guess is correct → success message
The process repeats until the correct number is guessed.
The total number of attempts is displayed at the end.
📂 File Structure
number_guessing_game.py – Main Python file
README.md – Project documentation
▶️ How to Run
Install Python on your system
Open terminal or command prompt
Navigate to the project folder
Run the program:
python number_guessing_game.py
📊 Example Output
Enter your guess: 30  Too Low! Try again  Enter your guess: 80  Too High! Try again  Enter your guess: 55  Correct! You guessed the number in 3 attempts
⚠️ Error Handling
Handles invalid input (e.g., non-numeric values)
Ensures guesses are within the valid range (1–100)
Prevents program crashes
🔮 Future Enhancements
Add difficulty levels (Easy, Medium, Hard)
Limit number of attempts
Add score system


Create GUI with Tkinter


Store high scores in a file
👨‍💻 Conclusion
This project is a beginner-friendly Python application that helps in understanding core concepts like loops, conditions, and user input. It can be extended into a more advanced interactive game.

👤 Author
Your Name
Manshi Chauahn
