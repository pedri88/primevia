from tkinter import *

root = Tk()
root.title("اعداد اول")
root.geometry("450x500")

# ---------------- داده‌ها ----------------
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

# ---------------- متغیرها ----------------
active_questions = []
user_answers = []
current_index = 0
timer_time = 30
timer_running = False

# ---------------- فریم‌ها ----------------
menu_frame = Frame(root)
quiz_frame = Frame(root)
result_frame = Frame(root)

# ---------------- منو ----------------
def show_menu():
    result_frame.pack_forget()
    quiz_frame.pack_forget()
    menu_frame.pack(expand=True)

Label(menu_frame, text="اعداد اول", font=("Vazirmatn", 22, "bold")).pack(pady=30)

Button(menu_frame, text="اعداد اول و مرکب", width=25,
       command=lambda: start_quiz(0,10)).pack(pady=5)
Button(menu_frame, text="اول بودن اعداد", width=25,
       command=lambda: start_quiz(10,20)).pack(pady=5)
Button(menu_frame, text="غربال", width=25,
       command=lambda: start_quiz(20,30)).pack(pady=5)

# ---------------- آزمون ----------------
timer_label = Label(quiz_frame, font=("Arial",14))
timer_label.pack(pady=5)

question_label = Label(quiz_frame, wraplength=380, font=("Vazirmatn",14))
question_label.pack(pady=10)

buttons = []

def start_quiz(start,end):
    global active_questions,user_answers,current_index,timer_time,timer_running
    active_questions = questions[start:end]
    user_answers = [None]*10
    current_index = 0
    timer_time = 30
    timer_running = True
    menu_frame.pack_forget()
    quiz_frame.pack()
    update_timer()
    show_question()

def update_timer():
    global timer_time,timer_running
    if not timer_running: return
    timer_label.config(text=f"⏱ {timer_time}")
    if timer_time == 0:
        timer_running = False
        show_results()
        return
    timer_time -= 1
    root.after(1000,update_timer)

def show_question():
    q = active_questions[current_index]
    question_label.config(text=f"{current_index+1}/10\n\n{q['question']}")
    for b in buttons: b.destroy()
    buttons.clear()
    for c in q["choices"]:
        b = Button(quiz_frame,text=c,width=20,
                   command=lambda x=c: select_answer(x))
        b.pack(pady=3)
        buttons.append(b)

def select_answer(ans):
    user_answers[current_index] = ans
    next_question()

def next_question():
    global current_index
    if current_index < 9:
        current_index += 1
        show_question()
    else:
        show_results()

# ---------------- نتیجه ----------------
def show_results():
    global timer_running
    timer_running = False
    quiz_frame.pack_forget()
    result_frame.pack(fill=BOTH,expand=True)

    for w in result_frame.winfo_children():
        w.destroy()

    correct = sum(1 for i,q in enumerate(active_questions)
                  if user_answers[i]==q["answer"])
    Label(result_frame,text=f"نتیجه: {correct} از 10",
          font=("Arial",16,"bold")).pack(pady=10)

    for i,q in enumerate(active_questions):
        Label(result_frame,text=q["question"],wraplength=400).pack()
        Label(result_frame,
              text=f"پاسخ شما: {user_answers[i] or '—'} | پاسخ صحیح: {q['answer']}",
              fg="green" if user_answers[i]==q["answer"] else "red").pack(pady=3)

    Button(result_frame,text="بازگشت به منو",width=20,
           command=show_menu).pack(pady=15)

# ---------------- اجرا ----------------
show_menu()
root.mainloop()
