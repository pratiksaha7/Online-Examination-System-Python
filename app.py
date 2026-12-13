import tkinter as tk
from tkinter import ttk, messagebox

from questions import questions

from database import (
    create_tables,
    save_result,
    get_leaderboard
)



class OnlineExam:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Online Examination System"
        )

        self.root.geometry(
            "1200x800"
        )

        self.root.configure(
            bg="#F4F6F9"
        )

        self.root.resizable(
            False,
            False
        )

        self.student_name = ""

        self.style = ttk.Style()

        self.style.theme_use(
            "clam"
        )

        self.style.configure(
            "Custom.TButton",
            font=("Segoe UI", 11, "bold"),
            padding=8
        )

        create_tables()

        self.login_screen()


    def clear_window(self):

        for widget in self.root.winfo_children():

            widget.destroy()


    def login_screen(self):

        self.clear_window()

        title = tk.Label(
            self.root,
            text="ONLINE EXAMINATION SYSTEM",
            font=("Segoe UI", 26, "bold"),
            fg="#1E3A8A",
            bg="#F4F6F9"
        )

        title.pack(
            pady=20
        )

        subtitle = tk.Label(
            self.root,
            text="Python OOP Assessment Portal",
            font=("Segoe UI", 12),
            bg="#F4F6F9"
        )

        subtitle.pack()

        card = tk.Frame(
            self.root,
            bg="white",
            bd=2,
            relief="solid"
        )

        card.pack(
            padx=50,
            pady=20,
            fill="x"
        )

        instructions = """
1. Total Questions : 25
2. Time Limit : 10 Minutes
3. Each Question Carries 1 Mark
4. No Negative Marking
5. Results Are Stored In MySQL
6. Use Question Navigator
7. Review Answers After Exam
8. Submit Before Leaving
"""

        tk.Label(
            card,
            text="INSTRUCTIONS",
            font=("Segoe UI", 18, "bold"),
            fg="#2563EB",
            bg="white"
        ).pack(
            pady=20
        )

        tk.Label(
            card,
            text=instructions,
            font=("Segoe UI", 12),
            bg="white",
            justify="left"
        ).pack()

        tk.Label(
            card,
            text="Student Name",
            font=("Segoe UI", 12, "bold"),
            bg="white"
        ).pack(
            pady=(20, 5)
        )

        self.name_entry = ttk.Entry(
            card,
            width=40
        )

        self.name_entry.pack()

        ttk.Button(
            card,
            text="Start Examination",
            style="Custom.TButton",
            command=self.start_exam
        ).pack(
            pady=20
        )


    def start_exam(self):

        name = self.name_entry.get().strip()

        if not name:

            messagebox.showerror(
                "Error",
                "Please enter your name"
            )

            return

        self.student_name = name

        self.exam_screen()

    def exam_screen(self):

        self.clear_window()

        self.current_question = 0
        self.user_answers = [None] * len(questions)
        self.time_left = 600

        header = tk.Frame(
            self.root,
            bg="#1E3A8A",
            height=60
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text=f"Candidate : {self.student_name}",
            bg="#1E3A8A",
            fg="white",
            font=("Segoe UI",16,"bold")
        ).pack(
            side="left",
            padx=20,
            pady=15
        )

        self.timer_label = tk.Label(
            header,
            text="10:00",
            bg="#1E3A8A",
            fg="white",
            font=("Segoe UI",16,"bold")
        )

        self.timer_label.pack(
            side="right",
            padx=20
        )

        self.progress_frame = tk.Frame(
        self.root,
        bg="lightgray",
        height=25
        )

        self.progress_frame.pack(
        fill="x",
        padx=20,
        pady=10
        )

        self.progress_fill = tk.Frame(
        self.progress_frame,
        bg="#22C55E",
        height=25
        )

        self.progress_fill.place(
        x=0,
        y=0,
        width=0,
        relheight=1
        )

        self.progress_label = tk.Label(
        self.root,
        text="0% Completed",
        bg="#F4F6F9",
        font=("Segoe UI",10,"bold")
        )

        self.progress_label.pack()

        body = tk.Frame(
            self.root,
            bg="#F4F6F9"
        )

        body.pack(
            fill="both",
            expand=True
        )

        self.nav_frame = tk.Frame(
            body,
            bg="#E5E7EB",
            width=250
        )

        self.nav_frame.pack(
            side="left",
            fill="y"
        )

        self.build_palette()

        self.question_frame = tk.Frame(
            body,
            bg="white",
            bd=2,
            relief="solid"
        )

        self.question_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.question_number_label = tk.Label(
            self.question_frame,
            bg="white",
            font=("Segoe UI",18,"bold")
        )

        self.question_number_label.pack(
            pady=(20,10)
        )

        self.question_label = tk.Label(
            self.question_frame,
            bg="white",
            justify="left",
            wraplength=700,
            font=("Consolas",11)
        )

        self.question_label.pack(
            padx=20,
            pady=10,
            anchor="w"
        )

        self.answer_var = tk.IntVar()
        self.answer_var.set(-1)

        self.option_buttons = []

        for i in range(4):

            rb = tk.Radiobutton(
                self.question_frame,
                variable=self.answer_var,
                value=i,
                bg="white",
                font=("Segoe UI",12)
            )

            rb.pack(
                anchor="w",
                padx=40,
                pady=6
            )

            self.option_buttons.append(rb)

        button_frame = tk.Frame(
            self.question_frame,
            bg="white"
        )

        button_frame.pack(
            pady=25
        )

        tk.Button(
            button_frame,
            text="Previous",
            width=12,
            command=self.previous_question
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        tk.Button(
            button_frame,
            text="Next",
            width=12,
            command=self.next_question
        ).grid(
            row=0,
            column=1,
            padx=10
        )

        tk.Button(
            button_frame,
            text="Finish Test",
            width=15,
            bg="#22C55E",
            fg="white",
            command=self.finish_test
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.load_question()
        self.update_timer()

    def build_palette(self):

        self.question_buttons = []

        for i in range(len(questions)):

            btn = tk.Button(
                self.nav_frame,
                text=str(i+1),
                width=4,
                height=2,
                command=lambda x=i:
                self.goto_question(x)
            )

            btn.grid(
                row=i//5,
                column=i%5,
                padx=5,
                pady=5
            )

            self.question_buttons.append(btn)


    def load_question(self):

        q = questions[self.current_question]

        self.question_number_label.config(
            text=f"Question {self.current_question+1} of {len(questions)}"
        )

        self.question_label.config(
            text=q["question"]
        )

        for i in range(4):

            self.option_buttons[i].config(
                text=q["options"][i]
            )

        saved = self.user_answers[self.current_question]

        if saved is not None:
            self.answer_var.set(saved)
        else:
            self.answer_var.set(-1)

        progress_value = (
        (self.current_question + 1)
        / len(questions)
        ) * 100

        progress_width = int(
        (progress_value / 100) * 1000
        )

        self.progress_fill.place(
        x=0,
        y=0,
        width=progress_width,
        relheight=1
    )

        self.progress_label.config(
    text=f"{progress_value:.0f}% Completed"
)

        self.update_palette()


    def save_answer(self):

        if self.answer_var.get() != -1:

            self.user_answers[
                self.current_question
            ] = self.answer_var.get()


    def next_question(self):

        self.save_answer()

        if self.current_question < len(questions)-1:

            self.current_question += 1

        self.load_question()


    def previous_question(self):

        self.save_answer()

        if self.current_question > 0:

            self.current_question -= 1

        self.load_question()


    def goto_question(self,index):

        self.save_answer()

        self.current_question = index

        self.load_question()


    def update_palette(self):

        for i, btn in enumerate(
                self.question_buttons):

            if i == self.current_question:

                btn.config(
                    bg="#2563EB",
                    fg="white"
                )

            elif self.user_answers[i] is not None:

                btn.config(
                    bg="#22C55E",
                    fg="white"
                )

            else:

                btn.config(
                    bg="lightgray",
                    fg="black"
                )


    def update_timer(self):

        mins = self.time_left // 60

        secs = self.time_left % 60

        self.timer_label.config(
            text=f"{mins:02}:{secs:02}"
        )

        if self.time_left > 0:

            self.time_left -= 1

            self.root.after(
                1000,
                self.update_timer
            )

        else:

            messagebox.showinfo(
                "Time Over",
                "Exam submitted automatically."
            )

            self.finish_test()

    def calculate_grade(self, percentage):

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        else:
            return "F"


    def finish_test(self):

        self.save_answer()

        score = 0

        for i, q in enumerate(questions):

            if self.user_answers[i] == q["answer"]:
                score += 1

        total = len(questions)

        percentage = round(
            (score / total) * 100,
            2
        )

        grade = self.calculate_grade(
            percentage
        )

        status = (
            "PASS"
            if percentage >= 60
            else "FAIL"
        )

        try:

            save_result(
                self.student_name,
                score,
                total,
                percentage,
                grade,
                status
            )

        except Exception as e:

            print(
                "Database Error:",
                e
            )

        self.show_result_screen(
            score,
            total,
            percentage,
            grade,
            status
        )


    def show_result_screen(
            self,
            score,
            total,
            percentage,
            grade,
            status
    ):

        self.clear_window()

        wrong = total - score

        title = tk.Label(
            self.root,
            text="EXAM COMPLETED",
            font=("Segoe UI", 24, "bold"),
            fg="#1E3A8A",
            bg="#F4F6F9"
        )

        title.pack(
            pady=20
        )

        card = tk.Frame(
            self.root,
            bg="white",
            bd=2,
            relief="solid"
        )

        card.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=20
        )

        result_text = f"""
Student Name : {self.student_name}

Total Questions : {total}

Correct Answers : {score}

Wrong Answers : {wrong}

Percentage : {percentage} %

Grade : {grade}

Status : {status}
"""

        tk.Label(
            card,
            text=result_text,
            justify="left",
            bg="white",
            font=("Segoe UI", 14)
        ).pack(
            pady=20
        )

        tk.Button(
            card,
            text="Leaderboard",
            bg="#2563EB",
            fg="white",
            width=20,
            command=self.show_leaderboard
        ).pack(
            pady=10
        )

        tk.Button(
            card,
            text="Review Answers",
            bg="#F59E0B",
            fg="white",
            width=20,
            command=self.review_answers
        ).pack(
            pady=10
        )

        tk.Button(
            card,
            text="Exit",
            bg="#DC2626",
            fg="white",
            width=20,
            command=self.root.destroy
        ).pack(
            pady=10
        )


    def show_leaderboard(self):

        top = tk.Toplevel(
            self.root
        )

        top.title(
            "Leaderboard"
        )

        top.geometry(
            "800x450"
        )

        tk.Label(
            top,
            text="LEADERBOARD",
            font=("Segoe UI",18,"bold")
        ).pack(
            pady=15
        )

        columns = (
            "Name",
            "Score",
            "Percentage",
            "Grade"
        )

        tree = ttk.Treeview(
            top,
            columns=columns,
            show="headings"
        )

        for col in columns:

            tree.heading(
                col,
                text=col
            )

            tree.column(
                col,
                width=180
            )

        tree.pack(
            fill="both",
            expand=True
        )

        try:

            rows = get_leaderboard()

            for row in rows:

                tree.insert(
                    "",
                    tk.END,
                    values=row
                )

        except Exception as e:

            print(e)


    def review_answers(self):

        review = tk.Toplevel(
            self.root
        )

        review.title(
            "Review Answers"
        )

        review.geometry(
            "1000x700"
        )

        text = tk.Text(
            review,
            wrap="word",
            font=("Segoe UI",10)
        )

        text.pack(
            fill="both",
            expand=True
        )

        for i, q in enumerate(questions):

            user = self.user_answers[i]

            correct = q["answer"]

            if user is None:

                user_answer = (
                    "Not Attempted"
                )

            else:

                user_answer = (
                    q["options"][user]
                )

            correct_answer = (
                q["options"][correct]
            )

            result = (
                "Correct"
                if user == correct
                else "Wrong"
            )

            text.insert(
                tk.END,
f"""
========================================================

Question {i+1}

{q['question']}

Your Answer:
{user_answer}

Correct Answer:
{correct_answer}

Result:
{result}

========================================================

"""
            )

        text.config(
            state="disabled"
        )
root = tk.Tk()

app = OnlineExam(root)

root.mainloop()