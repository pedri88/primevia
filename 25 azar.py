from tkinter import *
import time

root = Tk()
root.title("Quiz")
root.geometry("420x400")

# داده‌های آزمون
questions = [
{"question":"در غربال اعداد 1 تا 50 کدام عدد دیرتر خط می‌خورد؟","choices":["30","45","25","21"],"answer":"25"},
{"question":"در غربال اعداد 1 تا 50 آخرین عددی که خط می‌خورد کدام است؟","choices":["49","50","25","35"],"answer":"49"},
{"question":"کدام عدد اول نیست؟","choices":["151","173","191","201"],"answer":"201"},
{"question":"در غربال اعداد 1 تا 10 چند عدد خط می‌خورند؟","choices":["4","5","6","3"],"answer":"6"},
{"question":"کدام عدد اول است؟","choices":["1+102²","102²+2","102²+6","هیچ‌کدام"],"answer":"هیچ‌کدام"},
{"question":"در غربال اعداد 1 تا 200، بعد از عدد 135 کدام عدد خط می‌خورد؟","choices":["138","136","145","141"],"answer":"141"},
{"question":"در روش غربال اعداد 1 تا 70 چند تا از مضرب‌های 3 خط می‌خورند؟","choices":["5","6","7","8"],"answer":"7"},
{"question":"در غربال اعداد 1 تا 8 چند عدد خط نمی‌خورند؟","choices":["2","3","4","5"],"answer":"4"},
{"question":"عدد 8 چند مقسوم‌علیه مرکب دارد؟","choices":["صفر","یک","دو","سه"],"answer":"دو"},
{"question":"در غربال اعداد اول 90 تا 120 هفدهمین عدد خط‌خورده کدام است؟","choices":["96","105","118","99"],"answer":"105"},
{"question":"در غربال اعداد 1 تا 35 بعد از 20 کدام عدد خط می‌خورد؟","choices":["30","25","22","27"],"answer":"22"},
{"question":"عدد 615 در غربال اعداد کوچکتر از 1000 چند بار خط می‌خورد؟","choices":["دو","سه","چهار","یک"],"answer":"دو"},
{"question":"کدام عدد نسبت به 70 اول است؟","choices":["2","5","7","3"],"answer":"3"},
{"question":"چند عدد کوچکتر از 7 نسبت به 7 اول‌اند؟","choices":["صفر","یک","دو","شش"],"answer":"شش"},
{"question":"چند عدد کوچکتر از 15 نسبت به 15 اول‌اند؟","choices":["2","4","6","8"],"answer":"8"},
{"question":"کدام دو عدد نسبت به هم اول هستند؟","choices":["2 و 6","3 و 9","31 و 62","21 و 32"],"answer":"21 و 32"},
{"question":"کدام جفت عدد نسبت به هم اول هستند؟","choices":["49 و 25","75 و 18","91 و 13","9 و 57"],"answer":"49 و 25"},
{"question":"کدام دو عدد نسبت به هم اول نیستند؟","choices":["31 و 13","72 و 27","25 و 16","73 و 72"],"answer":"72 و 27"},
{"question":"کدام عدد نسبت به 10 اول است؟","choices":["5","2","25","3"],"answer":"3"},
{"question":"کدام عدد اول نیست؟","choices":["51","29","37","41"],"answer":"51"},
{"question":"کدام عدد اول است؟","choices":["91","31","81","21"],"answer":"31"},
{"question":"مجموع مقسوم‌علیه‌های عدد 37 چند است؟","choices":["37","38","37×37","37×37+1"],"answer":"38"},
{"question":"بزرگ‌ترین عامل اول 2660 کدام است؟","choices":["133","19","13","7"],"answer":"19"},
{"question":"5 برابر مجموع دو عدد اول 155 است، عدد بزرگ‌تر؟","choices":["29","31","153","23"],"answer":"29"},
{"question":"بزرگ‌ترین عدد اول دو رقمی کدام است؟","choices":["99","97","91","98"],"answer":"97"},
{"question":"حاصل ضرب دو عدد اول 62 است، جمع آن‌ها؟","choices":["30","31","33","32"],"answer":"33"},
{"question":"چند عدد اول یک‌رقمی وجود دارد؟","choices":["2","3","4","5"],"answer":"4"},
{"question":"یک عدد اول چند مقسوم‌علیه اول دارد؟","choices":["صفر","یک","دو","بستگی دارد"],"answer":"یک"},
{"question":"کوچک‌ترین عدد اول کدام است؟","choices":["2","1","0","4"],"answer":"2"},
{"question":"کدام عدد نسبت به 24 اول است؟","choices":["6","9","25","12"],"answer":"25"}

]

current_index = 0
user_answers = [None] * len(questions)
buttons = []
end_btn = None

# برای تایمر
timer_label = Label(root, text="0:30", font=("Vazirmatn", 16), fg="blue")
timer_label.pack(pady=10)

label = Label(root, text="", font=("Vazirmatn", 14), wraplength=350, justify="center")
label.pack(pady=20)

timer_time = 30  # تایمر 30 ثانیه
timer_running = True

def update_timer():
    global timer_time, timer_running
    if timer_running:
        minutes = timer_time // 60
        seconds = timer_time % 60
        timer_label.config(text=f"{minutes:0>1}:{seconds:0>2}")

        if timer_time <= 10:
            timer_label.config(fg="red")
        if timer_time > 0:
            timer_time -= 1
            root.after(1000, update_timer)  # هر ثانیه تایمر را به روز کن
        else:
            timer_running = False
            lock_screen()  # قفل کردن صفحه
            show_end_button()  # نمایش صفحه پایان و نتایج

def lock_screen():
    for b in buttons:
        b.config(state="disabled")
    if prev_btn.winfo_manager():
        prev_btn.config(state="disabled")
    next_btn.config(state="disabled")

def show_question(index):
    global buttons, end_btn
    q = questions[index]
    label.config(text=f"سؤال {index + 1} از {len(questions)}:\n\n{q['question']}")

    # حذف دکمه‌های قبلی
    for b in buttons:
        b.destroy()
    buttons.clear()

    if end_btn:
        end_btn.destroy()

    # پنهان‌سازی/نمایش دکمه‌های پایین
    if index == 0:
        prev_btn.pack_forget()     # قبلی مخفی شود ولی جای دکمه‌ها به‌هم نمی‌ریزد
    else:
        if not prev_btn.winfo_manager():
            prev_btn.pack(side="left", padx=20)

    # ساخت گزینه‌ها
    for choice in q["choices"]:
        btn = Button(root, text=choice, width=20, bg="SystemButtonFace",
                     command=lambda c=choice: select_answer(c))
        btn.pack(pady=5)

        btn.bind("<Enter>", lambda e, b=btn: on_hover(b))
        btn.bind("<Leave>", lambda e, b=btn: on_leave(b))
        buttons.append(btn)

    # اگر پاسخی داده شده بود، رنگ انتخابی را نگه دار
    prev_answer = user_answers[index]
    if prev_answer is not None:
        for b in buttons:
            if b["text"] == prev_answer:
                b.config(bg="#1976D2", fg="white", relief="sunken")

def on_hover(button):
    if button["bg"] not in ["#1976D2"]:
        button.config(bg="#BBDEFB")

def on_leave(button):
    if button["bg"] not in ["#1976D2"]:
        button.config(bg="SystemButtonFace")

def select_answer(answer):
    global current_index
    user_answers[current_index] = answer

    for b in buttons:
        b.config(bg="SystemButtonFace", fg="black", relief="raised")

    for b in buttons:
        if b["text"] == answer:
            b.config(bg="#1976D2", fg="white", relief="sunken")

    root.after(300, next_question)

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
    global end_btn
    for b in buttons:
        b.destroy()
    buttons.clear()

    # پنهان کردن دکمه‌های قبلی و بعدی
    prev_btn.pack_forget()
    next_btn.pack_forget()

    label.config(text="🎉 سؤالات تمام شد! برای دیدن نتیجه دکمه‌ی زیر را بزنید 👇")
    end_btn = Button(root, text="نمایش نتیجه", bg="#4CAF50", fg="white",
                     width=15, height=2, command=show_results_window)
    end_btn.pack(pady=20)

def show_results_window():
    # ایجاد صفحه اسکرول
    result_window = Toplevel(root)
    result_window.title("نتایج آزمون")
    result_window.geometry("520x600")

    # شمارش پاسخ‌ها
    correct_count = sum(1 for i, q in enumerate(questions) if user_answers[i] == q["answer"])
    percent = round((correct_count / len(questions)) * 100)

    # استفاده از Canvas و Scrollbar برای اسکرول کردن
    canvas = Canvas(result_window)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = Scrollbar(result_window, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)

    canvas.config(yscrollcommand=scrollbar.set)

    main_frame = Frame(canvas)
    canvas.create_window((0, 0), window=main_frame, anchor="nw")

    Label(main_frame,
          text=f"✅ پاسخ‌های درست: {correct_count} از {len(questions)}  ({percent}%)",
          font=("Arial", 14, "bold"), fg="#2E7D32", justify="center").pack(pady=15)

    for i, q in enumerate(questions):
        Label(main_frame, text=f"{i + 1}. {q['question']}",
              font=("Arial", 12, "bold"), wraplength=480, justify="center").pack(pady=4)

        user_answer = user_answers[i] if user_answers[i] else "بی‌پاسخ"

        if user_answers[i] is None:
            user_color = "#555555"
        elif user_answers[i] == q["answer"]:
            user_color = "#2E7D32"
        else:
            user_color = "#C62828"

        Label(main_frame, text=f"پاسخ شما: {user_answer}",
              font=("Arial", 11), fg=user_color).pack()

        Label(main_frame, text=f"پاسخ درست: {q['answer']}",
              font=("Arial", 11), fg="#1565C0").pack(pady=(0, 10))

    Button(main_frame, text="بستن", bg="#f44336", fg="white", width=12,
           command=root.destroy).pack(pady=15)

    # به روز رسانی سایز Canvas
    main_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

# دکمه‌های پایین
control_frame = Frame(root)
control_frame.pack(side="bottom", pady=10)

prev_btn = Button(control_frame, text="قبلی", width=10, command=prev_question)
prev_btn.pack(side="left", padx=20)

next_btn = Button(control_frame, text="بعدی", width=10, command=next_question)
next_btn.pack(side="right", padx=20)

show_question(current_index)
update_timer()  # شروع تایمر

root.mainloop()
