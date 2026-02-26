from tkinter import *
import random, json, os
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

# ---------- فونت فارسی matplotlib ----------
from matplotlib import rcParams
rcParams['font.family'] = 'Vazirmatn'  # یا فونت فارسی نصب شده

root = Tk()
root.title("اعداد اول")
root.geometry("520x600")

# ---------- داده‌ها ----------
questions = [
# بخش اول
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
# بخش دوم
{"question":"در غربال اعداد 1 تا 35 بعد از 20 کدام عدد خط می‌خورد؟","choices":["30","25","22","27"],"answer":"22"},
{"question":"عدد 615 در غربال اعداد کوچکتر از 1000 چند بار خط می‌خورد؟","choices":["دو","سه","چهار","یک"],"answer":"دو"},
{"question":"کدام عدد نسبت به 70 اول است؟","choices":["2","5","7","3"],"answer":"3"},
{"question":"چند عدد کوچکتر از 7 نسبت به 7 اول‌اند؟","choices":["صفر","یک","دو","شش"],"answer":"شش"},
{"question":"چند عدد کوچکتر از 15 نسبت به 15 اول‌اند؟","choices":["2","4","6","8"],"answer":"8"},
{"question":"کدام دو عدد نسبت به هم اول هستند؟","choices":["2,6","3,9","31,62","21,32"],"answer":"21,32"},
{"question":"کدام جفت عدد نسبت به هم اول هستند؟","choices":["49,25","75,18","91,13","9,57"],"answer":"49,25"},
{"question":"کدام دو عدد نسبت به هم اول نیستند؟","choices":["31,13","72,27","25,16","73,72"],"answer":"72,27"},
{"question":"کدام عدد نسبت به 10 اول است؟","choices":["5","2","25","3"],"answer":"3"},
{"question":"کدام عدد اول نیست؟","choices":["51","29","37","41"],"answer":"51"},
# بخش سوم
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

# ---------- ذخیره نمره ----------
FILE = "progress.json"
def load_progress():
    if not os.path.exists(FILE):
        return {"section1":[],"section2":[],"section3":[]}
    with open(FILE,"r",encoding="utf-8") as f:
        return json.load(f)
def save_progress(section,score):
    data = load_progress()
    data[section].append(score)
    with open(FILE,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False)

# ---------- متغیرها ----------
active_questions = []
user_answers = []
current_index = 0
timer = 30
running = False
current_section = ""

# ---------- فریم‌ها ----------
menu = Frame(root)
quiz = Frame(root)
result = Frame(root)

# ---------- منو ----------
def show_menu():
    quiz.pack_forget()
    result.pack_forget()
    menu.pack(expand=True)

Label(menu,text="اعداد اول",font=("Vazirmatn",22,"bold")).pack(pady=25)
Button(menu,text="اعداد اول و مرکب",width=25,command=lambda:start_quiz(0,10,"section1")).pack(pady=5)
Button(menu,text="اول بودن اعداد",width=25,command=lambda:start_quiz(10,20,"section2")).pack(pady=5)
Button(menu,text="غربال",width=25,command=lambda:start_quiz(20,30,"section3")).pack(pady=5)
Button(menu,text="نمایش پیشرفت",width=25,command=lambda:show_progress_menu()).pack(pady=15)

# ---------- آزمون ----------
timer_label = Label(quiz,font=("Arial",14))
timer_label.pack(pady=5)
q_label = Label(quiz,wraplength=450,font=("Vazirmatn",14))
q_label.pack(pady=10)
buttons = []

def start_quiz(a,b,section):
    global active_questions,user_answers,current_index,timer,running,current_section
    current_section = section
    active_questions = questions[a:b].copy()
    random.shuffle(active_questions)
    for q in active_questions:
        q["choices"] = [c.replace(" و ",",") for c in q["choices"]]
        q["answer"] = q["answer"].replace(" و ",",")
    user_answers = [None]*10
    current_index = 0
    timer = 30
    running = True
    menu.pack_forget()
    result.pack_forget()
    quiz.pack()
    update_timer()
    show_question()

def update_timer():
    global timer,running
    if not running: return
    timer_label.config(text=f"⏱ {timer}")
    if timer == 0:
        running = False
        show_result()
        return
    timer -= 1
    root.after(1000,update_timer)

def show_question():
    q = active_questions[current_index]
    q_label.config(text=f"{current_index+1}/10\n\n{q['question']}")
    for b in buttons: b.destroy()
    buttons.clear()
    for c in q["choices"]:
        b = Button(quiz,text=c,width=22,command=lambda x=c: select_answer(x))
        b.pack(pady=3)
        buttons.append(b)

def select_answer(ans):
    global current_index
    user_answers[current_index] = ans
    if current_index < 9:
        current_index += 1
        show_question()
    else:
        show_result()

# ---------- نمایش پاسخنامه ----------
def show_result():
    global running
    running = False
    quiz.pack_forget()
    result.pack(fill=BOTH,expand=True)
    for w in result.winfo_children(): w.destroy()

    correct = sum(1 for i,q in enumerate(active_questions) if user_answers[i]==q["answer"])
    save_progress(current_section, correct)
    Label(result,text=f"نمره: {correct} از 10",font=("Arial",16,"bold")).pack(pady=10)

    # ---------- پاسخنامه اسکرول ----------
    canvas = Canvas(result)
    canvas.pack(side=LEFT,fill=BOTH,expand=True)
    scrollbar = Scrollbar(result,orient=VERTICAL,command=canvas.yview)
    scrollbar.pack(side=RIGHT,fill=Y)
    canvas.configure(yscrollcommand=scrollbar.set)
    frame = Frame(canvas)
    window = canvas.create_window((0,0), window=frame, anchor="n")

    def resize_frame(event):
        canvas.itemconfig(window, width=event.width)
    canvas.bind("<Configure>", resize_frame)

    for i,q in enumerate(active_questions):
        Label(frame,text=f"{i+1}. {q['question']}",font=("Arial",12,"bold"),
              wraplength=480,justify="center").pack(pady=4)
        user_ans = user_answers[i] if user_answers[i] else "بی‌پاسخ"
        color = "#2E7D32" if user_ans==q["answer"] else "#C62828" if user_ans!="بی‌پاسخ" else "#555555"
        Label(frame,text=f"پاسخ شما: {user_ans}",font=("Arial",11),fg=color,
              justify="center").pack()
        Label(frame,text=f"پاسخ درست: {q['answer']}",font=("Arial",11),fg="#1565C0",
              justify="center").pack(pady=(0,10))

    Button(frame,text="بازگشت به منو",width=20,command=show_menu).pack(pady=10)
    frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

# ---------- نمودار پیشرفت ----------
def draw_chart(section,title):
    data = load_progress()[section]
    if not data: return
    plt.plot(range(1,len(data)+1),data,marker="o")
    plt.ylim(0,10)
    plt.xlabel(get_display(arabic_reshaper.reshape("شماره آزمون")))
    plt.ylabel(get_display(arabic_reshaper.reshape("نمره")))
    plt.title(get_display(arabic_reshaper.reshape(title)))
    plt.grid(True)
    plt.show()

def show_progress_menu():
    win = Toplevel(root)
    win.title("نمایش پیشرفت")
    win.geometry("300x300")
    Button(win,text="اعداد اول و مرکب",width=25,command=lambda:draw_chart("section1","اعداد اول و مرکب")).pack(pady=10)
    Button(win,text="اول بودن اعداد",width=25,command=lambda:draw_chart("section2","اول بودن اعداد")).pack(pady=10)
    Button(win,text="غربال",width=25,command=lambda:draw_chart("section3","غربال")).pack(pady=10)

show_menu()
root.mainloop()
