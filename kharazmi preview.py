from tkinter import *

root = Tk()
root.title("Quiz")
root.geometry("400x350")

# لیست سوالات و جواب‌ها
questions = [
    {"question": "عدد شش چند مقسوم عليه اول دارد", "choices": ["1", "2", "3", "4"], "answer": "2"},
    {"question": "چند عدد وجود دارد که مقسوم عليه اول ندارند؟", "choices": ["صفر", "يک", "دو", "بي شمار"], "answer": "يک"},
    {"question": "کدام عدد نسبت به يک اول نيست؟", "choices": ["5", "3", "11", "همه اعداد"], "answer": "همه اعداد "}
]

current_index = 0

label = Label(root, text="", font=("Arial", 14))
label.pack(pady=20)

buttons = []

def show_question(index):
    global buttons
    q = questions[index]
    label.config(text=q["question"])
    for btn in buttons:
        btn.destroy()
    buttons = []
    for choice in q["choices"]:
        btn = Button(root, text=choice, width=10, command=lambda c=choice: check_answer(c))
        btn.pack(pady=5)
        buttons.append(btn)

def check_answer(answer):
    from tkinter import messagebox
    correct = questions[current_index]["answer"]
    if answer == correct:
        messagebox.showinfo("Result", "Correct!")
    else:
        messagebox.showerror("Result", "Wrong!")

def next_question():
    global current_index
    if current_index < len(questions) - 1:
        current_index += 1
        show_question(current_index)

def prev_question():
    global current_index
    if current_index > 0:
        current_index -= 1
        show_question(current_index)

# دکمه‌های بعدی و قبلی
prev_btn = Button(root, text="قبلی", width=10, command=prev_question)
prev_btn.pack(side="left", padx=20, pady=10)

next_btn = Button(root, text="بعدی", width=10, command=next_question)
next_btn.pack(side="right", padx=20, pady=10)

show_question(current_index)

root.mainloop()
