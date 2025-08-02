# main 
import tkinter as tk
from tkinter import ttk, messagebox
import json

from backend import load_knowledge_base

# Main window setup
root = tk.Tk()
root.title("Expert Career Planner")
root.geometry("800x600")
root.configure(bg="#f2f2f2")

# -----------------------------------------
# Shared user data
user_data = {
    "skills": "",
    "certificates": "",
    "has_cert": False,
    "daily_hours": 0,
    "duration_value": 0,
    "duration_unit": "Months",
    "career_path": "",
    "study_plan": ""
}

# -----------------------------------------
# 1. Welcome Screen
def show_welcome():
    clear_window()

    tk.Label(
        root,
        text="Welcome to the Expert study planning System",
        font=("Arial", 20, "bold"), 
        bg="#f2f2f2").pack(pady=60)
    tk.Button(
        root,
        text="Start Now",
        font=("Arial", 16),
        bg="#007acc",
        fg="white",
        padx=30,
        pady=10,
        command=show_skills_input).pack()

# -----------------------------------------
# 2. Current Skills Screen

def show_skills_input():
    clear_window()

    tk.Label(root, text="What skills do you currently have?", font=("Arial", 16), bg="#308ce2").pack(pady=20)
    tk.Label(root, text="Example: Python, Communication, Excel, Teamwork", font=("Arial", 12), bg="#f2f2f2", fg="gray").pack(pady=(0, 10))

    skills_entries = []
    skills_frame = tk.Frame(root, bg="#f2f2f2")
    skills_frame.pack()

    def create_entry():
        entry = tk.Entry(skills_frame, font=("Arial", 16), width=70)
        entry.pack(pady=5)
        skills_entries.append(entry)

    for _ in range(4):
        create_entry()

    def add_skill_entry():
        create_entry()
        # Move next button and "I have no skills" below new entry
        next_button.pack_forget()
        no_skills_button.pack_forget()
        add_button.pack_forget()
        next_button.pack(pady=30)
        no_skills_button.pack(pady=(5, 20))
        add_button.pack()

    def disable_entries():
        for entry in skills_entries:
            entry.delete(0, tk.END)
            entry.config(state="disabled")

    def enable_entries():
        for entry in skills_entries:
            entry.config(state="normal")

    def no_skills_selected():
        user_data["skills"] = []
        disable_entries()

    def save_skills():
        if any(entry.get().strip() for entry in skills_entries if entry.cget("state") == "normal"):
            user_data["skills"] = [entry.get().strip() for entry in skills_entries if entry.get().strip() and entry.cget("state") == "normal"]
        show_certificates()

    add_button = tk.Button(root, text="Add Another Skill", font=("Arial", 12), command=add_skill_entry)
    add_button.pack()

    no_skills_button = tk.Button(root, text="I have no skills", font=("Arial", 12), command=no_skills_selected)
    no_skills_button.pack(pady=(5, 20))

    next_button = tk.Button(root, text="Next", font=("Arial", 14), command=save_skills)
    next_button.pack(pady=30)


# -----------------------------------------
# 3. Professional Certificates Screen
def show_certificates():
    clear_window()

    tk.Label(root, text="Do you have professional certificates?", font=("Arial", 16), bg="#f2f2f2").pack(pady=20)

    cert_var = tk.StringVar(value="no")

    cert_entries = []  

    for _ in range(4):
        entry = tk.Entry(root, font=("Arial", 14), width=40)
        cert_entries.append(entry)

    def toggle_cert_fields():
        if cert_var.get() == "yes":
            for entry in cert_entries:
                entry.pack(pady=5)
        else:
            for entry in cert_entries:
                entry.pack_forget()

    tk.Radiobutton(root, text="Yes", variable=cert_var, value="yes", font=("Arial", 14), bg="#f2f2f2", command=toggle_cert_fields).pack()
    tk.Radiobutton(root, text="No", variable=cert_var, value="no", font=("Arial", 14), bg="#f2f2f2", command=toggle_cert_fields).pack()

    def save_certificates():
        user_data["has_cert"] = cert_var.get() == "yes"
        if user_data["has_cert"]:
            user_data["certificates"] = [entry.get() for entry in cert_entries if entry.get().strip() != ""]
        else:
            user_data["certificates"] = []
        show_daily_hours()

    tk.Button(root, text="Next", font=("Arial", 14), command=save_certificates).pack(pady=30)

# -----------------------------------------
# 4. Daily Study Hours Screen
def show_daily_hours():
    clear_window()

    tk.Label(root, text="How many hours can you study daily?", font=("Arial", 16), bg="#f2f2f2").pack(pady=20)
    hours_entry = tk.Entry(root, font=("Arial", 16), width=10)
    hours_entry.pack(pady=10)

    def save_hours():
        try:
            user_data["daily_hours"] = float(hours_entry.get())
            show_study_duration()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number of hours.")

    tk.Button(root, text="Next", font=("Arial", 14), command=save_hours).pack(pady=30)

# -----------------------------------------
# 5. Total Study Duration Screen
def show_study_duration():
    clear_window()

    tk.Label(root, text="What is your total planned study duration?", font=("Arial", 16), bg="#f2f2f2").pack(pady=20)
    duration_entry = tk.Entry(root, font=("Arial", 16), width=10)
    duration_entry.pack(pady=10)

    tk.Label(root, text="Select time unit:", font=("Arial", 14), bg="#f2f2f2").pack(pady=10)
    duration_unit = ttk.Combobox(root, values=["Weeks", "Months"], font=("Arial", 14), width=15)
    duration_unit.current(1)
    duration_unit.pack()

    def save_duration():
        try:
            user_data["duration_value"] = int(duration_entry.get())
            user_data["duration_unit"] = duration_unit.get()
            show_career_path()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric value.")

    tk.Button(root, text="Next", font=("Arial", 14), command=save_duration).pack(pady=30)

# -----------------------------------------
from tkinter import ttk

def show_career_path():
    clear_window()

    tk.Label(root, text="What is your desired career path?", font=("Arial", 16), bg="#f2f2f2").pack(pady=20)

    career_options = [
    "Web Development",
    "Data Science",
    "AI Engineer",  
    "Cybersecurity Specialist",
    "Mobile App Developer",
    "Network Engineer",
    "DevOps Engineer",
    "Database Administrator",
    "UI/UX Designer",
    "IT Support Specialist",
    "Machine Learning Engineer",
    "Business Analyst",
    "Blockchain Developer",
    "Computer Vision Engineer",
    "Robotics Engineer",
    "Embedded Systems Developer",
    "AR/VR Developer",
    "Technical Writer"
]




    # combobox list 
    career_combobox = ttk.Combobox(root, values=career_options, font=("Arial", 16), width=37, state="readonly")
    career_combobox.pack(pady=10)

    def save_career():
        selected_career = career_combobox.get()
        if selected_career:
            user_data["career_path"] = selected_career
            generate_plan()
        else:
            messagebox.showwarning("Missing Selection", "Please select a career path.")

    tk.Button(root, text="Generate Plan", font=("Arial", 14), command=save_career).pack(pady=30)

def filter_courses_by_skills(courses, user_skills):
    filtered = []
    user_skills_lower = [s.lower() for s in user_skills]
    for course in courses:
        if course["name"].lower() not in user_skills_lower:
            filtered.append(course)
    return filtered




def generate_study_schedule(courses, daily_hours, total_days):
    schedule = []
    current_day = 1
    total_available_hours = daily_hours * total_days

    level_order = {"beginner": 0, "intermediate": 1, "advanced": 2}
    sorted_courses = sorted(courses, key=lambda c: level_order.get(c["level"], 3))

    for course in sorted_courses:
        hrs = course["duration"]
        if hrs > total_available_hours:
            continue
        duration_days = max(1, round(hrs / daily_hours))
        end_day = current_day + duration_days - 1
        schedule.append({
            "title": course["name"],
            "duration_hours": hrs,
            "start_day": current_day,
            "end_day": end_day
        })
        current_day = end_day + 1
        total_available_hours -= hrs

        if total_available_hours <= 0:
            break

    return schedule



# -----------------------------------------
# 7. Study Plan Display Screen
def generate_plan():
    clear_window()
    knowledge = load_knowledge_base()

    path = user_data["career_path"]
    if path not in knowledge:
        messagebox.showerror("Error", "Career path not found in knowledge base.")
        return

    all_courses = knowledge[path]["courses"]
    user_skills = user_data.get("skills", [])

    # Filter courses based on skills
    filtered_courses = filter_courses_by_skills(all_courses, user_skills)

    # Calculate the total time available
    days = user_data["duration_value"] * (7 if user_data["duration_unit"] == "Weeks" else 30)
    total_hours = days * user_data["daily_hours"]

    # Generate a timeline
    schedule = generate_study_schedule(filtered_courses, user_data["daily_hours"], days)

    if not schedule:
        messagebox.showinfo("Info", "No courses available to fit your schedule.")
        return

    # View text plan
    plan_text = ""
    for item in schedule:
        plan_text += f"Day {item['start_day']} - {item['end_day']}: {item['title']} ({item['duration_hours']} hrs)\n"

    user_data["study_plan"] = plan_text

    # Show on the front
    tk.Label(root, text="Suggested Plan:", font=("Arial", 18, "bold"), bg="#f2f2f2").pack(pady=20)
    text_box = tk.Text(root, font=("Arial", 14), height=12, width=70)
    text_box.pack()
    text_box.insert("1.0", plan_text)
    text_box.config(state="disabled")

    btn_frame = tk.Frame(root, bg="#f2f2f2")
    btn_frame.pack(pady=20)

    tk.Button(btn_frame, text="Save Plan", font=("Arial", 14), command=lambda: messagebox.showinfo("Saved", "Your plan has been saved!")).pack(side="left", padx=20)
    tk.Button(btn_frame, text="Back to Start", font=("Arial", 14), command=show_welcome).pack(side="left", padx=20)


# -----------------------------------------
# Helper function to clear window
def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

# Start the application
show_welcome()
root.mainloop()
