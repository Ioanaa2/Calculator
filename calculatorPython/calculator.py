import tkinter as tk

class Calculator:
    def __init__(self,root):
        self.root=root
        self.root.title("Calculator")
        self.root.geometry("320x320")


        self.entry1=tk.Entry(self.root,width=20, font=("Arial",20,"bold"),bg="black", fg="lime", justify="right")
        self.entry1.grid(row=0,column=0, columnspan=4, pady=5, padx=10)

        buttons=[
            "7", "8", "9", "+",
            "4", "5", "6", "-",
            "1", "2", "3", "*",
            "0", "C", "/", "="
        ]

        row_index=1
        col_index=0
        for button in buttons:
            action= lambda x=button: self.on_click(x)
            tk.Button(self.root,text=button,width=5, height=3,bg="black", fg="lime", command=action).grid(row=row_index,column=col_index, padx=3, pady=3)
            col_index+=1
            if(col_index==4):
                col_index=0
                row_index+=1

    def on_click(self,x):
        if(x=="C"):
            self.entry1.delete(0,tk.END)
        elif(x=="="):
            try:
                expresion=self.entry1.get()
                result=eval(expresion)
                self.entry1.delete(0,tk.END)
                self.entry1.insert(0,result)
            except Exception:
                self.entry1.delete(0,tk.END)
                self.entry1.insert(0,"Error")
        else:
            self.entry1.insert(tk.END,x)

