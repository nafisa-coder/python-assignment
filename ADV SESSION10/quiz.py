
import tkinter as tk

root = tk.Tk()
root.title("Indian Geography Quiz")
root.geometry("450x350")

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Jaipur", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "2. Which is the longest river in India?",
        "options": ["Ganga", "Yamuna", "Godavari", "Narmada"],
        "answer": "Ganga"
    },
    {
        "question": "3. Which is the highest mountain peak in India?",
        "options": ["Nanda Devi", "K2", "Kangchenjunga", "Anamudi"],
        "answer": "Kangchenjunga"
    },
    {
        "question": "4. Which Indian state has the largest area?",
        "options": ["Maharashtra", "Rajasthan", "Gujarat", "Madhya Pradesh"],
        "answer": "Rajasthan"
    },
    {
        "question": "5. Which ocean lies south of India?",
        "options": ["Pacific", "Atlantic", "Indian Ocean", "Arctic"],
        "answer": "Indian Ocean"
    }
]

state = {"index": 0, "score": 0}

heading = tk.Label(
    root,
    text="Welcome to Indian Geography Quiz",
    font=("Arial", 16, "bold")
)
heading.pack(pady=15)

question_label = tk.Label(root, font=("Arial", 12))
question_label.pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=5)

score_label = tk.Label(root, text="Score: 0", font=("Arial", 11))
score_label.pack(pady=5)

options_frame = tk.Frame(root)
options_frame.pack()

buttons = []

def check(option):
    if option == questions[state["index"]]["answer"]:
        result_label.config(text="Correct!")
        state["score"] += 1
        score_label.config(text="Score: " + str(state["score"]))
    else:
        result_label.config(text="Wrong!")

    for button in buttons:
        button.config(state="disabled")

def load_question():
    question = questions[state["index"]]
    question_label.config(text=question["question"])
    result_label.config(text="")

    for i, option in enumerate(question["options"]):
        buttons[i].config(
            text=option,
            state="normal",
            command=lambda option=option: check(option)
        )

def next_question():
    if state["index"] < 4:
        state["index"] += 1
        load_question()
    else:
        show_result()

def show_result():
    question_label.pack_forget()
    result_label.pack_forget()
    score_label.pack_forget()
    options_frame.pack_forget()
    next_button.pack_forget()

    final_label.config(
        text="Your score: " + str(state["score"]) + "/5"
    )
    final_label.pack(pady=30)
    restart_button.pack()

def restart():
    state["index"] = 0
    state["score"] = 0

    final_label.pack_forget()
    restart_button.pack_forget()

    question_label.pack(pady=15)
    result_label.pack(pady=5)
    score_label.config(text="Score: 0")
    score_label.pack(pady=5)
    options_frame.pack()
    next_button.pack(pady=10)

    load_question()

for i in range(4):
    btn = tk.Button(options_frame, width=15)
    btn.grid(row=i // 2, column=i % 2, padx=5, pady=5)
    buttons.append(btn)

next_button = tk.Button(root, text="Next", command=next_question)
next_button.pack(pady=10)

final_label = tk.Label(root, font=("Arial", 16, "bold"))

restart_button = tk.Button(
    root,
    text="Restart",
    command=restart
)

load_question()

root.mainloop()