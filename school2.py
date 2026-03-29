import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------------- DATABASE ----------------

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT UNIQUE,
email TEXT,
password TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
gender TEXT,
course TEXT
)
""")

conn.commit()

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("School Management System")
root.geometry("1100x650")
root.configure(bg="#ECF0F1")

title_font=("Segoe UI",24,"bold")
label_font=("Segoe UI",12)
btn_font=("Segoe UI",10,"bold")

# ---------------- STYLE ----------------

style = ttk.Style()
style.theme_use("clam")

style.configure("Rounded.TButton",
                font=btn_font,
                padding=8)

# ---------------- VARIABLES ----------------

u_name=tk.StringVar()
em=tk.StringVar()
pas=tk.StringVar()
cpas=tk.StringVar()

l_name=tk.StringVar()
l_pas=tk.StringVar()

t_name=tk.StringVar()
t_gender=tk.StringVar()
t_course=tk.StringVar()

search_var=tk.StringVar()

selected_student_id=None

# ---------------- FRAMES ----------------

frame1=tk.Frame(root,bg="#ECF0F1")
frame2=tk.Frame(root,bg="#ECF0F1")
frame3=tk.Frame(root,bg="#ECF0F1")
frame4=tk.Frame(root,bg="#ECF0F1")

for f in (frame1,frame2,frame3,frame4):
    f.place(relwidth=1,relheight=1)

def show_frame(frame):
    frame.tkraise()

show_frame(frame1)

# ---------------- FULL CARD FUNCTION ----------------

def full_card(parent):
    c=tk.Frame(parent,bg="white")
    c.place(relwidth=1,relheight=1)
    return c

# ---------------- WELCOME PAGE ----------------

welcome_card=full_card(frame1)

center=tk.Frame(welcome_card,bg="white")
center.place(relx=0.5,rely=0.5,anchor="center")

tk.Label(center,text="WELCOME",
font=("Segoe UI",32,"bold"),
bg="white").pack(pady=30)

ttk.Button(center,text="Sign Up",
style="Rounded.TButton",
command=lambda:show_frame(frame2)).pack(pady=10)

ttk.Button(center,text="Login",
style="Rounded.TButton",
command=lambda:show_frame(frame3)).pack(pady=10)

# ---------------- SIGNUP PAGE ----------------

signup_card=full_card(frame2)

signup_center=tk.Frame(signup_card,bg="white")
signup_center.place(relx=0.5,rely=0.5,anchor="center")

tk.Label(signup_center,text="SIGN UP",
font=title_font,bg="white").grid(row=0,columnspan=2,pady=20)

tk.Label(signup_center,text="Username",bg="white").grid(row=1,column=0,pady=10)
tk.Entry(signup_center,textvariable=u_name).grid(row=1,column=1)

tk.Label(signup_center,text="Email",bg="white").grid(row=2,column=0,pady=10)
tk.Entry(signup_center,textvariable=em).grid(row=2,column=1)

tk.Label(signup_center,text="Password",bg="white").grid(row=3,column=0,pady=10)
tk.Entry(signup_center,textvariable=pas,show="*").grid(row=3,column=1)

tk.Label(signup_center,text="Confirm",bg="white").grid(row=4,column=0,pady=10)
tk.Entry(signup_center,textvariable=cpas,show="*").grid(row=4,column=1)

def signup():

    if u_name.get()=="" or em.get()=="" or pas.get()=="":
        messagebox.showerror("Error","All fields required")
        return

    if pas.get()!=cpas.get():
        messagebox.showerror("Error","Passwords do not match")
        return

    try:
        cur.execute("INSERT INTO users(username,email,password) VALUES(?,?,?)",
                    (u_name.get(),em.get(),pas.get()))
        conn.commit()

        messagebox.showinfo("Success","Account Created")

        u_name.set("")
        em.set("")
        pas.set("")
        cpas.set("")

        show_frame(frame3)

    except:
        messagebox.showerror("Error","Username already exists")

ttk.Button(signup_center,text="Submit",
style="Rounded.TButton",
command=signup).grid(row=5,columnspan=2,pady=20)

# ---------------- LOGIN PAGE ----------------

login_card=full_card(frame3)

login_center=tk.Frame(login_card,bg="white")
login_center.place(relx=0.5,rely=0.5,anchor="center")

tk.Label(login_center,text="LOGIN",
font=title_font,bg="white").grid(row=0,columnspan=2,pady=20)

tk.Label(login_center,text="Username",bg="white").grid(row=1,column=0,pady=10)
tk.Entry(login_center,textvariable=l_name).grid(row=1,column=1)

tk.Label(login_center,text="Password",bg="white").grid(row=2,column=0,pady=10)
tk.Entry(login_center,textvariable=l_pas,show="*").grid(row=2,column=1)

def login():

    cur.execute("SELECT * FROM users WHERE username=? AND password=?",
                (l_name.get(),l_pas.get()))

    if cur.fetchone():

        messagebox.showinfo("Success","Login Successful")

        l_name.set("")
        l_pas.set("")

        show_frame(frame4)

    else:
        messagebox.showerror("Error","Invalid credentials")

ttk.Button(login_center,text="Login",
style="Rounded.TButton",
command=login).grid(row=3,columnspan=2,pady=20)

# ---------------- STUDENT PAGE ----------------

sidebar=tk.Frame(frame4,bg="#2C3E50",width=200)
sidebar.pack(side="left",fill="y")

content=tk.Frame(frame4,bg="#ECF0F1")
content.pack(side="left",fill="both",expand=True)

# ---------------- SIDEBAR ANIMATION ----------------

sidebar_expanded=True

def toggle_sidebar():

    global sidebar_expanded

    if sidebar_expanded:
        sidebar.config(width=60)
        sidebar_expanded=False
    else:
        sidebar.config(width=200)
        sidebar_expanded=True

tk.Button(sidebar,text="☰",
bg="#2C3E50",fg="white",
border=0,
font=("Segoe UI",16),
command=toggle_sidebar).pack(pady=10)

# ---------------- CENTER CONTAINER (FIXED ALIGNMENT) ----------------

center_container=tk.Frame(content,bg="#ECF0F1")
center_container.place(relx=0.5,rely=0.45,anchor="center")

# ---------------- STUDENT FORM CARD ----------------

form_card=tk.Frame(center_container,bg="white",padx=40,pady=30)
form_card.pack()

tk.Label(form_card,text="Student Management",
font=title_font,bg="white").grid(row=0,columnspan=2,pady=10)

tk.Label(form_card,text="Full Name",bg="white").grid(row=1,column=0,pady=8,sticky="e")
tk.Entry(form_card,textvariable=t_name,width=30).grid(row=1,column=1,pady=8)

tk.Label(form_card,text="Gender",bg="white").grid(row=2,column=0,pady=8,sticky="e")

gender_combo=ttk.Combobox(form_card,
textvariable=t_gender,
values=["Male","Female"],
state="readonly",
width=27)

gender_combo.grid(row=2,column=1,pady=8)

tk.Label(form_card,text="Course",bg="white").grid(row=3,column=0,pady=8,sticky="e")
tk.Entry(form_card,textvariable=t_course,width=30).grid(row=3,column=1,pady=8)

# ---------------- SEARCH ----------------

search_frame=tk.Frame(form_card,bg="white")
search_frame.grid(row=4,columnspan=2,pady=10)

tk.Entry(search_frame,textvariable=search_var,width=25).grid(row=0,column=0,padx=5)

# ---------------- TABLE ----------------

table_frame=tk.Frame(content)
table_frame.place(relx=0.5,rely=0.82,anchor="center")

scroll=ttk.Scrollbar(table_frame)
scroll.pack(side="right",fill="y")

table=ttk.Treeview(table_frame,
columns=("ID","Name","Gender","Course"),
show="headings",
yscrollcommand=scroll.set,
height=8)

scroll.config(command=table.yview)

table.heading("Name",text="Full Name")
table.heading("Gender",text="Gender")
table.heading("Course",text="Course")

table.column("ID",width=0,stretch=False)

table.pack()

table.tag_configure("highlight",background="#D6EAF8")

# ---------------- TABLE SELECT ----------------

def select_student(event):

    global selected_student_id

    selected=table.focus()
    values=table.item(selected,"values")

    if values:
        selected_student_id=values[0]

        t_name.set(values[1])
        t_gender.set(values[2])
        t_course.set(values[3])

        table.item(selected,tags=("highlight",))

table.bind("<ButtonRelease-1>",select_student)

# ---------------- FUNCTIONS ----------------

def clear_entries():
    t_name.set("")
    t_gender.set("")
    t_course.set("")
    search_var.set("")

def view():

    for row in table.get_children():
        table.delete(row)

    cur.execute("SELECT * FROM students")

    for r in cur.fetchall():
        table.insert("",tk.END,values=r)

def register():

    if t_name.get()=="" or t_gender.get()=="" or t_course.get()=="":
        messagebox.showerror("Error","All fields required")
        return

    cur.execute("INSERT INTO students(name,gender,course) VALUES(?,?,?)",
                (t_name.get(),t_gender.get(),t_course.get()))

    conn.commit()

    messagebox.showinfo("Success","Student Registered")

    clear_entries()

    view()

def update():

    if selected_student_id is None:
        messagebox.showerror("Error","Select student first")
        return

    cur.execute("""UPDATE students
    SET name=?,gender=?,course=?
    WHERE id=?""",
    (t_name.get(),t_gender.get(),t_course.get(),selected_student_id))

    conn.commit()

    messagebox.showinfo("Success","Student Updated")

    clear_entries()

    view()

def delete():

    if selected_student_id is None:
        messagebox.showerror("Error","Select student first")
        return

    cur.execute("DELETE FROM students WHERE id=?",(selected_student_id,))
    conn.commit()

    messagebox.showinfo("Success","Student Deleted")

    clear_entries()

    view()

def search():

    keyword=search_var.get()

    for row in table.get_children():
        table.delete(row)

    cur.execute("""
    SELECT * FROM students
    WHERE name LIKE ? OR gender LIKE ? OR course LIKE ?
    """,('%'+keyword+'%','%'+keyword+'%','%'+keyword+'%'))

    rows=cur.fetchall()

    for r in rows:
        table.insert("",tk.END,values=r)

# ---------------- BUTTONS ----------------

btn_frame=tk.Frame(form_card,bg="white")
btn_frame.grid(row=5,columnspan=2,pady=15)

ttk.Button(btn_frame,text="Register",command=register).grid(row=0,column=0,padx=5)
ttk.Button(btn_frame,text="Update",command=update).grid(row=0,column=1,padx=5)
ttk.Button(btn_frame,text="Delete",command=delete).grid(row=0,column=2,padx=5)

ttk.Button(search_frame,text="Search",command=search).grid(row=0,column=1)

# ---------------- SIDEBAR BUTTONS ----------------

ttk.Button(sidebar,text="Students",command=view).pack(pady=10,padx=10)
ttk.Button(sidebar,text="Exit",command=lambda:show_frame(frame3)).pack(pady=10,padx=10)

# ---------------- RUN ----------------

root.mainloop()
