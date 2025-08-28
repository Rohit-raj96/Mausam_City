# interface.py (refreshed UI)
import requests
import mysql.connector as sql
import tkinter as tk
from tkinter import ttk, messagebox

# ----- DB -----
sql11 = sql.connect(
    host="127.0.0.1",
    user="root",
    password="12345",
    use_pure=True
)
cr = sql11.cursor()
cr.execute("USE library_db")

# ----- Root window -----
root = tk.Tk()
root.title("Swastik Library • Weather Signup")
root.geometry("900x560")
root.minsize(860, 520)

# Global style
root.configure(bg="#f6f7fb")
style = ttk.Style(root)
style.theme_use("clam")
style.configure("TLabel", font=("Segoe UI", 10), background="#ffffff")
style.configure("Hdr.TLabel", font=("Segoe UI Semibold", 14), background="#f6f7fb")
style.configure("Title.TLabel", font=("Segoe UI Semibold", 18), background="#f6f7fb")
style.configure("TButton", font=("Segoe UI", 10))
style.configure("Primary.TButton", font=("Segoe UI Semibold", 11))
style.configure("Card.TFrame", background="#ffffff", relief="groove", borderwidth=1)
style.map("TButton", relief=[("pressed", "sunken"), ("!pressed", "raised")])

# ----- Tk variables -----
fn = tk.StringVar()
ln = tk.StringVar()
prg = tk.StringVar()
email = tk.StringVar()
dpt = tk.StringVar()
cit_nm = tk.StringVar()
phone = tk.StringVar()

# ----- Layout: two columns -----
root.columnconfigure(0, weight=1, minsize=420)
root.columnconfigure(1, weight=1, minsize=420)
root.rowconfigure(1, weight=1)

# Header
# hdr = ttk.Label(root, text="Swastik Library Application", style="Title.TLabel")
# hdr.grid(row=0, column=0, columnspan=2, sticky="w", padx=24, pady=(16, 8))

subhdr = ttk.Label(root, text="Signup with details and see current weather for your city", style="Hdr.TLabel")
subhdr.grid(row=0, column=0, columnspan=2, sticky="w", padx=24, pady=(0, 8))

# ----- Left card: Signup form -----
left = ttk.Frame(root, style="Card.TFrame", padding=20)
left.grid(row=1, column=0, sticky="nsew", padx=(24, 12), pady=(8, 24))
for i in range(8):
    left.rowconfigure(i, weight=0)
left.columnconfigure(0, weight=0)
left.columnconfigure(1, weight=1)

ttk.Label(left, text="Signup details").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

def add_row(r, text, var, placeholder=""):
    ttk.Label(left, text=text).grid(row=r, column=0, sticky="w", pady=6, padx=(0, 8))
    e = ttk.Entry(left, textvariable=var)
    e.grid(row=r, column=1, sticky="ew", pady=6)
    if placeholder and not var.get():
        var.set("")
    return e

e_fn = add_row(1, "First name", fn)
e_ln = add_row(2, "Last name", ln)
e_prg = add_row(3, "Program", prg)
e_email = add_row(4, "Email", email)
e_dpt = add_row(5, "Department", dpt)
e_city = add_row(6, "City", cit_nm)
e_phone = add_row(7, "Phone", phone)

btns = ttk.Frame(left, style="Card.TFrame")
btns.grid(row=8, column=0, columnspan=2, sticky="e", pady=(12, 0))
def clear_form():
    for v in (fn, ln, prg, email, dpt, cit_nm, phone):
        v.set("")
ttk.Button(btns, text="Clear", command=clear_form).grid(row=0, column=0, padx=(0, 8))
# submit button wired later after function defined

# ----- Right card: Weather + status -----
right = ttk.Frame(root, style="Card.TFrame", padding=20)
right.grid(row=1, column=1, sticky="nsew", padx=(12, 24), pady=(8, 24))
right.columnconfigure(1, weight=1)

ttk.Label(right, text="Current weather").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

ttk.Label(right, text="City").grid(row=1, column=0, sticky="w", padx=(0, 8))
city_entry = ttk.Entry(right, textvariable=cit_nm)
city_entry.grid(row=1, column=1, sticky="ew")

sep = ttk.Separator(right)
sep.grid(row=2, column=0, columnspan=2, sticky="ew", pady=12)

lbl_c_title = ttk.Label(right, text="Temperature (°C)")
lbl_c_val = ttk.Label(right, text="--", font=("Segoe UI Semibold", 12))
lbl_f_title = ttk.Label(right, text="Temperature (°F)")
lbl_f_val = ttk.Label(right, text="--", font=("Segoe UI Semibold", 12))
lbl_cond_title = ttk.Label(right, text="Condition")
lbl_cond_val = ttk.Label(right, text="--", font=("Segoe UI Semibold", 12))

lbl_c_title.grid(row=3, column=0, sticky="w", pady=4)
lbl_c_val.grid(row=3, column=1, sticky="w", pady=4)
lbl_f_title.grid(row=4, column=0, sticky="w", pady=4)
lbl_f_val.grid(row=4, column=1, sticky="w", pady=4)
lbl_cond_title.grid(row=5, column=0, sticky="w", pady=4)
lbl_cond_val.grid(row=5, column=1, sticky="w", pady=4)

status = ttk.Label(right, text="", foreground="#0b5", background="#ffffff")
status.grid(row=6, column=0, columnspan=2, sticky="w", pady=(10, 0))

def set_status(msg, ok=True):
    status.configure(text=msg, foreground=("#0b5" if ok else "#c00"))

# ----- Logic -----
def fetch_weather_and_save():
    city = cit_nm.get().strip()
    if not city:
        set_status("Please enter a city.", ok=False)
        city_entry.focus_set()
        return

    # very basic validation
    if not fn.get().strip() or not email.get().strip():
        set_status("First name and Email are required.", ok=False)
        return

    url = f"https://api.weatherapi.com/v1/current.json?key=638ba7c08aa4460794393515231104&q={city}"
    btn_submit.state(["disabled"])
    set_status("Fetching weather…", ok=True)
    root.update_idletasks()

    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()

        c = data["current"]["temp_c"]
        f = data["current"]["temp_f"]
        cond = data["current"]["condition"]["text"]
        lbl_c_val.configure(text=str(c))
        lbl_f_val.configure(text=str(f))
        lbl_cond_val.configure(text=cond)

        cr.execute(
    """
    INSERT INTO student
      (fn, ln, prg, email, dpt, cit_nm, phone, temp_c, temp_f, condition_txt)
    VALUES
      (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """,
    (
      fn.get().strip(), ln.get().strip(), prg.get().strip(),
      email.get().strip(), dpt.get().strip(), city, phone.get().strip(),
      c, f, cond
    )
)


        sql11.commit()
        set_status("Saved and updated weather successfully.")
    except Exception as e:
        set_status(f"Error: {e}", ok=False)
    finally:
        btn_submit.state(["!disabled"])

# Buttons (after function so command resolves)
# ttk.Button(btns, text="Use City Weather", command=lambda: fetch_weather_and_save()).grid(row=0, column=1, padx=(0, 8))
btn_submit = ttk.Button(btns, text="Submit & Get Weather", style="Primary.TButton", command=fetch_weather_and_save)
btn_submit.grid(row=0, column=2)

# Keyboard convenience
e_fn.focus_set()
root.bind("<Return>", lambda _e: fetch_weather_and_save())

root.mainloop()
