from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
front_img = "images/card_front.png"
back_img = "images/card_back.png"

try:
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    data = pandas.read_csv("data/french_words.csv")
finally:
    data_as_dict = data.to_dict(orient="records")
    print(data_as_dict)
    word = random.choice(data_as_dict)


def next_card_maintain():
    global word,flip_timer
    window.after_cancel(flip_timer)
    word = random.choice(data_as_dict)
    french = word["French"]
    canvas.itemconfig(card_title, text = "French")
    canvas.itemconfig(card_word, text = french,fill = "black")
    canvas.itemconfig(card_background, image=fr)
    flip_timer = window.after(3000,eng_tr)

def next_card_remove():
    global word
    data_as_dict.remove(word)
    new_df = pandas.DataFrame(data_as_dict)
    new_df.to_csv("data/words_to_learn.csv",index=False)
    next_card_maintain()

def eng_tr():
    eng = word["English"]
    canvas.itemconfig(card_background,image = en)
    canvas.itemconfig(card_title, text="English")
    canvas.itemconfig(card_word, text=eng, fill = "White")

window = Tk()
window.config(pady=20,padx=20,bg = BACKGROUND_COLOR)
window.title("Language")

# create a variable timer that can be used to disable the timer after sometime
flip_timer =  window.after(3000,eng_tr)

canvas = Canvas(width=800,height=526)
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)

fr = PhotoImage(file=front_img)
en  = PhotoImage(file=back_img)

card_background= canvas.create_image(400,263,image=fr)
canvas.grid(row=0,column=0,columnspan=2)
card_title = canvas.create_text(400,150,text="Language here",font=("Arial",40,"italic"))
card_word = canvas.create_text(400, 263, text="word here", font=("Arial", 40, "italic"))

btn_image1 =  PhotoImage(file="images/right.png")
btn_image2 =  PhotoImage(file="images/wrong.png")
correct_btn = Button(image=btn_image1, highlightthickness=0, command=next_card_remove)
correct_btn.grid(row=1,column=1)

wrong_btn = Button(image=btn_image2, highlightthickness=0, command=next_card_maintain)
wrong_btn.grid(row=1,column=0)

next_card_maintain()

window.mainloop()


