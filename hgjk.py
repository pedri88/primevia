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

    # حذف گزینه‌های قبلی
    for btn in buttons:
        btn.destroy()
    buttons = []

    # حذف دکمه‌ی پایان در صورت وجود
    if end_btn:
        end_btn.destroy()
        end_btn = None

    # ساخت گزینه‌ها
    for choice in q["choices"]:
        btn = Button(root, text=choice, width=20, command=lambda c=choice: save_and_next(c))
        btn.pack(pady=5)
        buttons.append(btn)

def save_and_next(answer):
    """ذخیره پاسخ و رفتن به سؤال بعدی (خودکار)"""
    global current_index
    user_answers[current_index] = answer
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
    end_btn = Button(root, text="پایان آزمون", width=15, bg="#4CAF50", fg="white", command=show_results_window)
    end_btn.pack(pady=20)

def show_results_window():
    """باز کردن پنجره‌ی جدید و نمایش نتایج در آن"""
    result_window = Toplevel(root)
    result_window.title("نتایج آزمون")
    result_window.geometry("450x500")

    correct_count = 0
    for i, q in enumerate(questions):
        if user_answers[i] == q["answer"]:
            correct_count += 1

    # عنوان نمره
    score_label = Label(result_window, 
                        text=f"✅ تعداد پاسخ‌های درست: {correct_count} از {len(questions)}",
                        font=("Arial", 14, "bold"), fg="#2E7D32")
    score_label.pack(pady=15)

    # نمایش هر سؤال و پاسخ‌ها
    frame = Frame(result_window)
    frame.pack(pady=10)

    for i, q in enumerate(questions):
        q_label = Label(frame, text=f"{i + 1}. {q['question']}", font=("Arial", 12, "bold"), wraplength=400, justify="right")
        q_label.pack(anchor="w", pady=3)

        ans_label = Label(frame, text=f"پاسخ شما: {user_answers[i]}", font=("Arial", 11))
        ans_label.pack(anchor="w")

        correct_label = Label(frame, text=f"پاسخ درست: {q['answer']}", font=("Arial", 11), fg="#1565C0")
        correct_label.pack(anchor="w", pady=(0, 10))

    # دکمه خروج
    exit_btn = Button(result_window, text="بستن", width=12, bg="#f44336", fg="white", command=root.destroy)
    exit_btn.pack(pady=15)

show_question(current_index)

# دکمه‌های کنترل پایین
control_frame = Frame(root)
control_frame.pack(side="bottom", pady=10)

prev_btn = Button(control_frame, text="قبلی", width=10, command=prev_question)
prev_btn.pack(side="left", padx=20)

next_btn = Button(control_frame, text="بعدی", width=10, command=next_question)
next_btn.pack(side="right", padx=20)

root.mainloop()
