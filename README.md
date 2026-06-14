# Quiz Management System

A Python-based Quiz Management System built using CustomTkinter.

## Features

### User Authentication
- User Registration
- User Login
- Admin Login
- Student Login
- User data stored in JSON format

### Quiz Module
- Loads questions dynamically from `questions.json`
- Multiple-choice questions (MCQs)
- Automatic answer validation
- Score calculation
- Final result display
- Option to finish the test before answering all questions

### Admin Module
- Admin login access
- Manage quiz questions
- Add or update questions

### User Interface
- Modern GUI using CustomTkinter
- Dark Mode interface
- Interactive quiz navigation

## Technologies Used

- Python 3
- CustomTkinter
- JSON
- Tkinter
- Git & GitHub

## Project Structure

```text
Quiz/
│
├── login.py
├── mainq.py
├── admin.py
├── questions.json
├── users.json
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Quiz.git
cd Quiz
```

### Install Dependencies

```bash
pip install customtkinter
```

### Run Application

```bash
python login.py
```

## Default Admin Account

```text
Username: admin
Password: admin123
```

## Sample Question Format

Questions are stored in `questions.json`:

```json
{
  "question": "Who developed Python?",
  "A": "James Gosling",
  "B": "Dennis Ritchie",
  "C": "Guido van Rossum",
  "D": "Bjarne Stroustrup",
  "answer": "C"
}
```

## Quiz Workflow

1. Register/Login
2. Start Quiz
3. Select an answer
4. Submit Answer
5. Continue to next question
6. Finish test anytime using the Finish Test button
7. View final score

## Future Enhancements

- Database integration (SQLite/MySQL)
- Timer for quizzes
- Subject-wise quizzes
- Randomized questions
- Leaderboard system
- Export results to PDF
- Student performance analytics

## Author

Sathvika Vallapu


## License

This project is developed for educational purposes.
