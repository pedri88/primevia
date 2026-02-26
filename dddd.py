from tkinter import *
from tkinter import messagebox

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
user_answers = [None] * len(questions)  # ذخیره‌ی پاسخ‌های کاربر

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
        btn = Button(root, text=choice, width=10, command=lambda c=choice: save_answer(c))
        btn.pack(pady=5)
        buttons.append(btn)

def save_answer(answer):
    user_answers[current_index] = answer

def next_question():
    global current_index
    if current_index < len(questions) - 1:
        current_index += 1
        show_question(current_index)
    else:
        show_results()

def prev_question():
    global current_index
    if current_index > 0:
        current_index -= 1
        show_question(current_index)

def show_results():
    correct_count = 0
    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            correct_count += 1

    result_text = f"تعداد پاسخ‌های درست: {correct_count} از {len(questions)}\n\n"
    for i, q in enumerate(questions):
        result_text += f"{i+1}. {q['question']}\n"
        result_text += f"پاسخ شما: {user_answers[i]}\n"
        result_text += f"پاسخ درست: {q['answer']}\n\n"

    messagebox.showinfo("نتیجه آزمون", result_text)
    root.destroy()  # بستن برنامه بعد از نمایش نتایج

# دکمه‌های بعدی و قبلی
prev_btn = Button(root, text="قبلی", width=10, command=prev_question)
prev_btn.pack(side="left", padx=20, pady=10)

next_btn = Button(root, text="بعدی", width=10, command=next_question)
next_btn.pack(side="right", padx=20, pady=10)

show_question(current_index)

root.mainloop()


