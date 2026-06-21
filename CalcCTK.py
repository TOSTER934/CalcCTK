import customtkinter as ct

def calc():
    a = int(enry2.get())
    b = int(enry.get())
    op = entry1.get()
    if op == "+":
       result = a + b
    elif op == "-":
       result = a - b
    elif op == "/":
       result = a / b
    elif op == "*":
       result = a * b
    print(result)
    lab.configure(text=result)

app = ct.CTk()
app.title("Calculator")
app.geometry("400x180")



#input
entry1 = ct.CTkEntry(app, placeholder_text="+,/,-,*")
entry1.pack(pady=10)

enry2 = ct.CTkEntry(app)
enry2.pack(pady=2)

enry = ct.CTkEntry(app)
enry.pack(pady=1)
#input end

lab = ct.CTkLabel(app, text="Result.....")
lab.pack(pady=1)

btn = ct.CTkButton(app, text="result", command=calc)
btn.pack(pady=1)

app.mainloop()
