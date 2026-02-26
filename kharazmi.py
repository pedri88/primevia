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
next_btn = None
end_btn = None

def show_question(index):
    global buttons, next_btn, end_btn
    q = questions[index]
    label.config(text=f"سوال {index+1} از {len(questions)}:\n\n{q['question']}")
    
    # حذف دکمه‌های قبلی
    for btn in buttons:
        btn.destroy()
    buttons = []
    
    # حذف دکمه‌های کنترلی قبلی
    if next_btn:
        next_btn.destroy()
    if end_btn:
        end_btn.destroy()
    
    # ساخت دکمه‌های گزینه‌ها
    for choice in q["choices"]:
        btn = Button(root, text=choice, width=20, command=lambda c=choice: save_and_next(c))
        btn.pack(pady=5)
        buttons.append(btn)

def save_and_next(answer):
    """ذخیره پاسخ و رفتن به سوال بعدی یا پایان"""
    global current_index
    user_answers[current_index] = answer
    
    if current_index < len(questions) - 1:
        current_index += 1
        show_question(current_index)
    else:
        show_end_button()

def show_end_button():
    """نمایش دکمه پایان در انتهای آزمون"""
    global end_btn
    for btn in buttons:
        btn.destroy()
    label.config(text="سوالات تمام شد! برای دیدن نتیجه دکمه‌ی زیر را بزنید 👇")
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
        result_text += f"{i+1}. {q['question']}\n"
        result_text += f"پاسخ شما: {user_answers[i]}\n"
        result_text += f"پاسخ درست: {q['answer']}\n\n"

    messagebox.showinfo("نتیجه آزمون", result_text)
    root.destroy()

show_question(current_index)
root.mainloop()
