from tkinter import *
from tkinter import messagebox
window = Tk()
window.geometry("400x400")

def keyEvent(event):
    messagebox.showinfo("키보드 이벤트", "눌린 키: Shift + 아래쪽 화살표" + chr(event.keycode))

window.bind("<Shift-Down>",keyEvent)
def clickMouse(event) :
    txt= ""
    if event.num == 1 :
        txt += "마우스 왼쪽 버튼이 ("
    elif event.num == 3 :
        txt += "마우스 오른쪽 버튼이 ("


    txt += str(event.y) + "," + str(event.x) + ")에서 클릭됨"
    label1.configure(text=txt)


label1= Label(window, text= "이곳이 바뀜")
window.bind("<Button>", clickMouse)

label1.pack(expand =1, anchor = CENTER)
window.mainloop()

##import tkinter as tk
##from PIL import Image, ImageTk, ImageOps
##window = tk.Tk()
##window.geometry("140x140")

##image_path = r"C:\Users\Admin\Documents\20261442_js_python\python\11rd\image\이채영.jpg"

##img=Image.open(image_path)
##img_resized = ImageOps.contain(img, (200, 200))
##tk_img = ImageTk.PhotoImage(img_resized)
##label = tk.Label(window, image=tk_img)
##label.image = tk_img
##label.pack(pady=10)

##btnlist = [NONE] * 4
##fnamelist = ["gimo.gif", "cute.gif", "mouse.gif", "gun.gif"]
##for i in range(0,10):
    ##btnlist[i] = Button(window, text="버튼" + str(i+1))

##for btn in btnlist:
    ##btn.pack(side=TOP, fill=X, padx=10, pady=10)

##photolist=[NONE] * 4
##i,k=0,0
##xPos,yPos=0,0
##num=0

##for i in range(0,4):
    ##photolist[i] = PhotoImage(file=r"C:\Users\Admin\Documents\20261442_js_python\python\11rd\image/" + fnamelist[i])
    ##btnlist[i] = Button(window, image=photolist[i])

##for i in range(0,2):
    ##for k in range(0,2):
        ##btnlist[num].place(x=xPos, y=yPos)
        ##xPos += 70
        ##num += 1
    ##xPos = 0
    ##yPos += 70
