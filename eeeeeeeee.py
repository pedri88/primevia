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
user_answers = [None] * len(questions)

label = Label(root, text="", font=("Arial", 14), wraplength=350, justify="center")
label.pack(pady=20)

buttons = []
end_btn = None

def show_question(index):
    global buttons, end_btn
    q = questions[index]
    label.config(text=f"سؤال {index + 1} از {len(questions)}:\n\n{q['question']}")

    # حذف دکمه‌های گزینه‌های قبلی
    for btn in buttons:
        btn.destroy()
    buttons = []

    # حذف دکمه‌ی پایان در صورت وجود
    if end_btn:
        end_btn.destroy()
        end_btn = None

    # ساخت دکمه‌های گزینه‌ها
    for choice in q["choices"]:
        btn = Button(root, text=choice, width=20, command=lambda c=choice: save_and_next(c))
        btn.pack(pady=5)
        buttons.append(btn)

def save_and_next(answer):
    """ذخیره پاسخ و رفتن به سؤال بعدی (خودکار)"""
    global current_index
    user_answers[current_index] = answer

    # اگر سؤال آخر نیست → برو سؤال بعدی
    if current_index < len(questions) - 1:
        current_index += 1
        show_question(current_index)
    else:
        show_end_button()

def next_question():
    global current_index
    if current_index < len(questions) - 1:
        current_index += 1
        show_question(current_index)
    else:
        show_end_button()

def prev_question():
    global current_index
    if current_index > 0:
        current_index -= 1
        show_question(current_index)

def show_end_button():
    """نمایش دکمه پایان در انتهای آزمون"""
    global end_btn
    for btn in buttons:
        btn.destroy()
    label.config(text="سؤالات تمام شد! برای دیدن نتیجه دکمه‌ی زیر را بزنید 👇")
    end_btn = Button(root, text="پایان آزمون", width=15, bg="#4CAF50", fg="white", command=show_results)
    end_btn.pack(pady=20)

def show_results():
    """نمایش نتیجه آزمون"""
    correct_count = 0
    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            correct_count += 1

    result_text = f"✅ تعداد پاسخ‌های درست: {correct_count} از {len(questions)}\n\n"
    for i, q in enumerate(questions):
        result_text += f"{i + 1}. {q['question']}\n"
        result_text += f"پاسخ شما: {user_answers[i]}\n"
        result_text += f"پاسخ درست: {q['answer']}\n\n"

    messagebox.showinfo("نتیجه آزمون", result_text)
    root.destroy()

# دکمه‌های کنترل
control_frame = Frame(root)
control_frame.pack(side="bottom", pady=10)

prev_btn = Button(control_frame, text="قبلی", width=10, command=prev_question)
prev_btn.pack(side="left", padx=20)

next_btn = Button(control_frame, text="بعدی", width=10, command=next_question)
next_btn.pack(side="right", padx=20)

show_question(current_index)
root.mainloop()
