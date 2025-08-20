import tkinter as tk
from tkinter import messagebox, ttk
import time, random

questions = [
    {
        "question": "Which fort is the birthplace of Chhatrapati Shivaji Maharaj?",
        "options": ["Rajgad Fort", "Raigad Fort", "Purnadar Fort", "Shivneri Fort"],
        "answer": "Shivneri Fort"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Jupiter", "Mars", "Venus"],
        "answer": "Mars"
    },
    {
        "question": "Who developed Python programming language?",
        "options": ["James Gosling", "Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "What is the percentage of water on Earth's surface?",
        "options": ["Approximately 51%", "Approximately 60%", "Approximately 61%", "Approximately 71%"],
        "answer": "Approximately 71%"
    }
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GK Quiz Game")
        self.root.geometry("600x480")
        self.root.configure(bg="#f0f0f0")

        self.username = ""
        self.q_index = 0
        self.score = 0
        self.selected_option = tk.StringVar()
        self.timer_seconds = 15  

        self.title_label = tk.Label(root, text=" GK Quiz Game ", 
                                    font=("Arial", 22, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=30)
        self.animate_title()

        
        self.name_label = tk.Label(root, text="Enter Your Name:", font=("Arial", 10), bg="#f0f0f0")
        self.name_label.pack(pady=10)

        self.name_entry = tk.Entry(root, font=("Arial", 14))
        self.name_entry.pack(pady=5)

        self.play_button = tk.Button(root, text=" Play", font=("Arial", 14), 
                                     command=self.start_quiz, bg="#2196F3", fg="white", width=12)
        self.play_button.pack(pady=20)

    def animate_title(self):
        colors = ["#ff1744", "#f50057", "#d500f9", "#651fff", "#2979ff", "#00e676", "#ff9100"]
        current_color = colors[int(time.time() * 2) % len(colors)]
        self.title_label.config(fg=current_color)
        self.root.after(300, self.animate_title)

    def start_quiz(self):
        self.username = self.name_entry.get().strip()
        if not self.username:
            messagebox.showwarning("Name Required", "Please enter your name before playing!")
            return

        
        self.name_label.pack_forget()
        self.name_entry.pack_forget()
        self.play_button.pack_forget()

        
        random.shuffle(questions)
        self.q_index = 0
        self.score = 0

        self.question_label = tk.Label(self.root, text="", font=("Arial", 15, "bold"), 
                                       bg="#f0f0f0", wraplength=500, justify="left")
        self.question_label.pack(pady=20)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(self.root, text="", variable=self.selected_option, value="", 
                                 font=("Arial", 13), bg="#f0f0f0", anchor="w")
            btn.pack(fill="x", padx=60, pady=5)
            self.option_buttons.append(btn)

        self.timer_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"), fg="red", bg="#f0f0f0")
        self.timer_label.pack(pady=5)

        
        self.progress = ttk.Progressbar(self.root, length=300, mode="determinate")
        self.progress.pack(pady=5)
        self.progress["maximum"] = self.timer_seconds

        self.next_button = tk.Button(self.root, text="Next ", font=("Arial", 13), 
                                     command=self.next_question, bg="#4CAF50", fg="white", width=12)
        self.next_button.pack(pady=20)

        self.load_question()

    def load_question(self):
        self.selected_option.set(None)
        question_data = questions[self.q_index]
        self.question_label.config(text=f"{self.q_index + 1}. {question_data['question']}")

        for i, option in enumerate(question_data['options']):
            self.option_buttons[i].config(text=option, value=option)

        self.start_timer()

    def start_timer(self):
        self.time_left = self.timer_seconds
        self.progress["value"] = 0
        self.update_timer()

    def update_timer(self):
        if self.time_left > 0:
            self.timer_label.config(text=f" Time Left: {self.time_left}s")
            self.progress["value"] = self.timer_seconds - self.time_left
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.next_question()

    def next_question(self):
        selected = self.selected_option.get()
        correct_answer = questions[self.q_index]['answer']
        if selected == correct_answer:
            self.score += 1

        self.q_index += 1
        if self.q_index < len(questions):
            self.load_question()
        else:
            self.show_result()

    def show_result(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        percentage = (self.score/len(questions))*100
        result_text = f" Quiz Completed \n\nPlayer: {self.username}\nScore: {self.score}/{len(questions)}\nPercentage: {percentage:.2f}%"
        result_label = tk.Label(self.root, text=result_text, font=("Arial", 16, "bold"), bg="#f0f0f0")
        result_label.pack(pady=40)

        restart_button = tk.Button(self.root, text=" Restart", font=("Arial", 14), 
                                   command=self.restart_quiz, bg="#FF9800", fg="white", width=12)
        restart_button.pack(pady=10)

        exit_button = tk.Button(self.root, text=" Exit", font=("Arial", 14), 
                                command=self.root.destroy, bg="#F44336", fg="white", width=12)
        exit_button.pack(pady=10)

    def restart_quiz(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)  

root = tk.Tk()
app = QuizApp(root)
root.mainloop()