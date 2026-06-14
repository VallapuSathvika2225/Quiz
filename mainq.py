import customtkinter as ctk
import json
from tkinter import messagebox

ctk.set_appearance_mode("dark")


class QuizWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Quiz Management System")
        self.geometry("800x600")

        # Load Questions
        try:
            with open("questions.json", "r") as f:
                self.questions = json.load(f)
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Could not load questions.json\n\n{e}"
            )
            self.destroy()
            return

        self.current_question = 0
        self.score = 0

        # Title
        title = ctk.CTkLabel(
            self,
            text="Quiz Questions",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        # Question Number
        self.question_count = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 16)
        )
        self.question_count.pack()

        # Question Text
        self.question_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 18),
            wraplength=700,
            justify="left"
        )
        self.question_label.pack(pady=20)

        # Option Variable
        self.option_var = ctk.StringVar()

        # Options Frame
        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.pack(pady=10)

        self.radio_buttons = []

        # Submit Button
        self.submit_btn = ctk.CTkButton(
            self,
            text="Submit Answer",
            command=self.check_answer
        )
        self.submit_btn.pack(pady=10)

        # Finish Test Button
        self.finish_btn = ctk.CTkButton(
            self,
            text="Finish Test",
            command=self.finish_test
        )
        self.finish_btn.pack(pady=10)

        # Result Label
        self.result_label = ctk.CTkLabel(
            self,
            text=""
        )
        self.result_label.pack(pady=10)

        self.load_question()

    def load_question(self):

        if self.current_question >= len(self.questions):
            self.show_result()
            return

        q = self.questions[self.current_question]

        self.question_count.configure(
            text=f"Question {self.current_question + 1} of {len(self.questions)}"
        )

        self.question_label.configure(
            text=q["question"]
        )

        self.option_var.set("")

        # Remove previous radio buttons
        for btn in self.radio_buttons:
            btn.destroy()

        self.radio_buttons.clear()

        options = [
            ("A", q["A"]),
            ("B", q["B"]),
            ("C", q["C"]),
            ("D", q["D"])
        ]

        for key, value in options:

            rb = ctk.CTkRadioButton(
                self.options_frame,
                text=f"{key}. {value}",
                variable=self.option_var,
                value=key
            )

            rb.pack(anchor="w", pady=5)

            self.radio_buttons.append(rb)

        self.result_label.configure(text="")

    def check_answer(self):

        selected = self.option_var.get()

        if selected == "":
            messagebox.showwarning(
                "Warning",
                "Please select an answer."
            )
            return

        correct = self.questions[self.current_question]["answer"]

        if selected == correct:
            self.score += 1
            self.result_label.configure(
                text="✅ Correct!"
            )
        else:
            correct_text = self.questions[self.current_question][correct]

            self.result_label.configure(
                text=f"❌ Wrong! Correct Answer: {correct}. {correct_text}"
            )

        self.current_question += 1

        self.after(1000, self.load_question)

    def finish_test(self):

        confirm = messagebox.askyesno(
            "Finish Test",
            "Are you sure you want to submit the test now?"
        )

        if confirm:
            self.show_result()

    def show_result(self):

        # Remove option buttons
        for btn in self.radio_buttons:
            btn.destroy()

        self.radio_buttons.clear()

        # Disable buttons
        self.submit_btn.destroy()
        self.finish_btn.destroy()

        self.question_count.configure(
            text="Quiz Completed"
        )

        self.question_label.configure(
            text=""
        )

        percentage = (self.score / len(self.questions)) * 100

        self.result_label.configure(
            text=(
                f"Final Score: {self.score}/{len(self.questions)}\n"
                f"Percentage: {percentage:.2f}%"
            )
        )


if __name__ == "__main__":
    app = QuizWindow()
    app.mainloop()