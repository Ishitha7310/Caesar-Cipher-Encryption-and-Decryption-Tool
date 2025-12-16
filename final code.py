#Final code
from tkinter import *
from tkinter import ttk
loweral="abcdefghijklmnopqrstuvwxyz"
upperal="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

win=Tk()
win.title("ceaser cipher")

def caesarencrypt(str, n):
  str1=''
  for ch in str:
    if ch in loweral:
      pos1=loweral.index(ch)
      pos2=(pos1+n)%26
      str1=str1+loweral[pos2]
    elif ch in upperal:
      pos1=upperal.index(ch)
      pos2=(pos1+n)%26
      str1=str1+upperal[pos2]
    else:
      str1+=ch
  return str1

def caesardecrypt(str, n):
  str1=''
  for ch in str:
    if ch in loweral:
      pos1=loweral.index(ch)
      pos2=(pos1-n)%26
      str1=str1+loweral[pos2]
    elif ch in upperal:
      pos1=upperal.index(ch)
      pos2=(pos1-n)%26
      str1=str1+upperal[pos2]
    else:
      str1+=ch
  return str1

def on_click():
  inp=inp_var.get()
  op=operation.get()
  shift=var.get()

  if inp=="":
    output="Error: Enter something to encrypt/decrypt"
    out_var.set(output)
    out.config(fg="red")
  elif shift==0:
    output="Error: choose shift value from 1-25"
    out_var.set(output)
    out.config(fg="red")
  elif op=="encrypt":
    output=caesarencrypt(inp,shift)
    out_var.set(output)
    out.config(fg="black")
  elif op=="decrypt":
    output=caesardecrypt(inp,shift)
    out_var.set(output)
    out.config(fg="black")

inp_var=StringVar()
inlabel=Label(win,text="Enter your message").grid(row=0,column=0,sticky="w")
txt=ttk.Entry(win, textvariable=inp_var)
txt.grid(row=0,column=1,sticky="ew")

var=IntVar()
shiftlabel=Label(win,text="Enter the number of shifts").grid(row=1,column=0,sticky="w")
num=ttk.Spinbox(win,textvariable=var, from_=1,to=25,state='readonly')
num.grid(row=1,column=1,sticky="ew")

out_var=StringVar()
outlabel=Label(win,text="Encrypted/Decrypted message").grid(row=2,column=0,sticky="w")
out=Label(win,text="",textvariable=out_var)
out.grid(row=2,column=1,sticky="ew")

opt=["encrypt","decrypt"]
operation=StringVar()
column=0
for options in opt:
  ttk.Radiobutton(win,text=options.title(),value=options,variable=operation).grid(row=3,column=column)
  column+=1

button=Button(win,text="click to encrypt/decrypt",command=on_click)
button.grid(row=4,column=0,columnspan=2,sticky='ew')
win.mainloop()