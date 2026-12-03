import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import random

from logic import load_learners, validate_row, calculate_outcome
from database import (
    create_table,
    import_learners,
    add_learner,
    get_all_learners,
    find_learner,
    update_quiz_mark,
    delete_learner
)


def open_guessing_game():
    """Open the learning break number-guessing game."""

    game_window = tk.Toplevel(root)
    game_window.title("Learning Break Game")
    game_window.geometry("400x350")
    game_window.resizable(False, False)

    secret_number = random.randint(1, 5)
    attempts = 0
    game_over = False

    title = ttk.Label(
        game_window,
        text="NUMBER GUESSING GAME",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=15)

    instructions = ttk.Label(
        game_window,
        text="Guess a number between 1 and 5.\nYou have three valid attempts."
    )
    instructions.pack(pady=10)

    guess_entry = ttk.Entry(game_window, width=15, justify="center")
    guess_entry.pack(pady=10)

    result_label = ttk.Label(
        game_window,
        text="Enter your guess.",
        font=("Arial", 11)
    )
    result_label.pack(pady=10)

    attempts_label = ttk.Label(
        game_window,
        text="Attempts used: 0 / 3"
    )
    attempts_label.pack(pady=5)

    def check_guess():
        nonlocal attempts, game_over

        if game_over:
            return

        guess_text = guess_entry.get().strip()

        try:
            guess = int(guess_text)
        except ValueError:
            result_label.config(
                text="Enter a valid whole number from 1 to 5."
            )
            return

        if guess < 1 or guess > 5:
            result_label.config(
                text="Your guess must be between 1 and 5."
            )
            return

        attempts += 1
        attempts_label.config(
            text=f"Attempts used: {attempts} / 3"
        )

        guess_entry.delete(0, tk.END)

        if guess == secret_number:
            result_label.config(
                text="Correct! You win!"
            )
            game_over = True

        elif attempts == 3:
            result_label.config(
                text=f"Game over! The number was {secret_number}."
            )
            game_over = True

        elif guess < secret_number:
            result_label.config(text="Too low. Try again!")

        else:
            result_label.config(text="Too high. Try again!")

    def new_game():
        nonlocal secret_number, attempts, game_over

        secret_number = random.randint(1, 5)
        attempts = 0
        game_over = False

        guess_entry.delete(0, tk.END)

        result_label.config(text="New game started. Enter your guess.")
        attempts_label.config(text="Attempts used: 0 / 3")

        guess_button.config(state="normal")
        guess_entry.config(state="normal")

    def finish_game():
        guess_button.config(state="disabled")
        guess_entry.config(state="disabled")
        result_label.config(
            text=result_label.cget("text") + " Start a new game."
        )

    def check_guess_and_finish():
        check_guess()

        if game_over:
            finish_game()

    guess_button = ttk.Button(
        game_window,
        text="Submit Guess",
        command=check_guess_and_finish
    )
    guess_button.pack(pady=10)

    new_game_button = ttk.Button(
        game_window,
        text="New Game",
        command=new_game
    )
    new_game_button.pack(pady=5)


def start_database():
    """Create the database and import valid CSV records."""

    create_table()

    if Path("learners.csv").exists():
        accepted, rejected = load_learners("learners.csv")
        import_learners(accepted)
        return len(accepted), len(rejected)

    return 0, 0


def refresh_records():
    """Display all saved learner records."""

    for item in learner_table.get_children():
        learner_table.delete(item)

    records = get_all_learners()

    for learner in records:
        learner_table.insert(
            "",
            tk.END,
            values=(
                learner[0],
                learner[1],
                learner[2],
                learner[3],
                learner[4],
                learner[6],
                f"R{learner[7]:.2f}"
            )
        )

    status_label.config(
        text=f"Records displayed: {len(records)}"
    )


def get_form_data():
    """Read and validate the form fields."""

    row = {
        "learner_id": id_entry.get(),
        "name": name_entry.get(),
        "programme": programme_entry.get(),
        "quiz_mark": mark_entry.get(),
        "learner_type": type_combo.get(),
        "registered_on": date_entry.get()
    }

    return validate_row(row)


def add_record():
    try:
        learner = get_form_data()
        add_learner(learner)

        refresh_records()
        clear_form()

        status_label.config(text="Learner added successfully.")
        messagebox.showinfo("Success", "Learner saved successfully.")

    except ValueError as error:
        messagebox.showerror("Validation Error", str(error))

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


def find_record():
    learner_id = id_entry.get().strip()

    if not learner_id:
        messagebox.showwarning(
            "Missing ID",
            "Enter a learner ID to search."
        )
        return

    try:
        learner = find_learner(learner_id)

        if learner is None:
            status_label.config(text="Learner not found.")
            messagebox.showinfo("Search", "No learner found.")
            return

        name_entry.delete(0, tk.END)
        name_entry.insert(0, learner[1])

        programme_entry.delete(0, tk.END)
        programme_entry.insert(0, learner[2])

        mark_entry.delete(0, tk.END)
        mark_entry.insert(0, str(learner[3]))

        type_combo.set(learner[4])

        date_entry.delete(0, tk.END)
        date_entry.insert(0, learner[5])

        status_label.config(text="Learner found.")

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


def update_record():
    learner_id = id_entry.get().strip()

    try:
        # Validate the new quiz mark.
        new_mark = int(mark_entry.get().strip())

        if new_mark < 0 or new_mark > 100:
            raise ValueError("Quiz mark must be between 0 and 100.")

        outcome = calculate_outcome(new_mark)

        rows_changed = update_quiz_mark(
            learner_id,
            new_mark,
            outcome
        )

        if rows_changed == 0:
            messagebox.showinfo("Update", "Learner not found.")
        else:
            refresh_records()
            status_label.config(text="Quiz mark updated successfully.")
            messagebox.showinfo("Success", "Quiz mark updated.")

    except ValueError as error:
        messagebox.showerror("Validation Error", str(error))

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


def delete_record():
    learner_id = id_entry.get().strip()

    if not learner_id:
        messagebox.showwarning("Missing ID", "Enter a learner ID.")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete learner {learner_id}?"
    )

    if not confirm:
        return

    try:
        rows_changed = delete_learner(learner_id)

        if rows_changed == 0:
            messagebox.showinfo("Delete", "Learner not found.")
        else:
            refresh_records()
            clear_form()
            status_label.config(text="Learner deleted successfully.")
            messagebox.showinfo("Success", "Learner deleted.")

    except Exception as error:
        messagebox.showerror("Database Error", str(error))


def clear_form():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    programme_entry.delete(0, tk.END)
    mark_entry.delete(0, tk.END)
    type_combo.set("")
    date_entry.delete(0, tk.END)


def select_record(event):
    selected = learner_table.selection()

    if not selected:
        return

    values = learner_table.item(selected[0], "values")

    id_entry.delete(0, tk.END)
    id_entry.insert(0, values[0])

    find_record()


# Create database and import CSV records.
try:
    accepted_count, rejected_count = start_database()
    startup_message = (
        f"CSV records checked. Accepted: {accepted_count}, "
        f"Rejected: {rejected_count}"
    )
except Exception as error:
    startup_message = f"Database startup error: {error}"


# Create the main application window.
root = tk.Tk()
root.title("Learner Success Desk")
root.geometry("1000x650")
root.minsize(800, 550)

heading = ttk.Label(
    root,
    text="LEARNER SUCCESS DESK",
    font=("Arial", 20, "bold")
)
heading.pack(pady=15)


# The learner input form.
form = ttk.LabelFrame(root, text="Learner Information", padding=12)
form.pack(fill="x", padx=15, pady=5)

ttk.Label(form, text="Learner ID").grid(row=0, column=0, sticky="w", padx=5, pady=5)
id_entry = ttk.Entry(form, width=25)
id_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(form, text="Full Name").grid(row=0, column=2, sticky="w", padx=5, pady=5)
name_entry = ttk.Entry(form, width=25)
name_entry.grid(row=0, column=3, padx=5, pady=5)

ttk.Label(form, text="Programme").grid(row=1, column=0, sticky="w", padx=5, pady=5)
programme_entry = ttk.Entry(form, width=25)
programme_entry.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(form, text="Quiz Mark").grid(row=1, column=2, sticky="w", padx=5, pady=5)
mark_entry = ttk.Entry(form, width=25)
mark_entry.grid(row=1, column=3, padx=5, pady=5)

ttk.Label(form, text="Learner Type").grid(row=2, column=0, sticky="w", padx=5, pady=5)
type_combo = ttk.Combobox(
    form,
    values=["Standard", "Funded"],
    state="readonly",
    width=22
)
type_combo.grid(row=2, column=1, padx=5, pady=5)

ttk.Label(form, text="Registration Date").grid(row=2, column=2, sticky="w", padx=5, pady=5)
date_entry = ttk.Entry(form, width=25)
date_entry.grid(row=2, column=3, padx=5, pady=5)


# Action buttons.
buttons = ttk.Frame(root)
buttons.pack(pady=10)

ttk.Button(buttons, text="Add Learner", command=add_record).grid(row=0, column=0, padx=5)
ttk.Button(buttons, text="Find ID", command=find_record).grid(row=0, column=1, padx=5)
ttk.Button(buttons, text="Update Quiz Mark", command=update_record).grid(row=0, column=2, padx=5)
ttk.Button(buttons, text="Delete Learner", command=delete_record).grid(row=0, column=3, padx=5)
ttk.Button(buttons, text="Refresh", command=refresh_records).grid(row=0, column=4, padx=5)
ttk.Button(buttons, text="Clear Form", command=clear_form).grid(row=0, column=5, padx=5)
ttk.Button(
    buttons,
    text="Learning Break Game",
    command=open_guessing_game
).grid(row=0, column=6, padx=5)

# The learner records table.
table_frame = ttk.LabelFrame(root, text="Saved Learner Records", padding=10)
table_frame.pack(fill="both", expand=True, padx=15, pady=5)

columns = (
    "ID", "Name", "Programme", "Mark",
    "Type", "Outcome", "Fee"
)

learner_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    learner_table.heading(column, text=column)
    learner_table.column(column, width=120, anchor="center")

learner_table.pack(fill="both", expand=True)

learner_table.bind("<<TreeviewSelect>>", select_record)


# Show status message.
status_label = ttk.Label(
    root,
    text=startup_message,
    relief="sunken",
    anchor="w"
)
status_label.pack(fill="x", padx=15, pady=10)


# Load saved records and start the application.
refresh_records()
root.mainloop()