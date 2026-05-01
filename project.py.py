from tkinter import *
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- DATABASE ----------------
conn = sqlite3.connect("movies.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS movies(
    title TEXT,
    year INTEGER,
    genre TEXT,
    rating REAL
)
""")
conn.commit()

# ---------------- FUNCTIONS ----------------

def add_movie():
    try:
        title = title_entry.get()
        year = int(year_entry.get())
        genre = genre_entry.get()
        rating = float(rating_entry.get())

        cursor.execute("INSERT INTO movies VALUES (?,?,?,?)",
                       (title, year, genre, rating))
        conn.commit()

        result_label.config(text="Movie Added Successfully!")

        title_entry.delete(0, END)
        year_entry.delete(0, END)
        genre_entry.delete(0, END)
        rating_entry.delete(0, END)

    except ValueError:
        result_label.config(text="Enter valid Year & Rating!")

def view_movies():
    cursor.execute("SELECT * FROM movies")
    rows = cursor.fetchall()

    output.delete(1.0, END)

    for row in rows:
        output.insert(END, str(row) + "\n")

def show_top_movie():
    cursor.execute("SELECT title, MAX(rating) FROM movies")
    result = cursor.fetchone()

    if result[0] is None:
        result_label.config(text="No movies found!")
    else:
        result_label.config(text=f"Top Movie: {result[0]}")

def show_graph():
    df = pd.read_sql_query("SELECT * FROM movies", conn)

    if df.empty:
        result_label.config(text="No data to show!")
        return

    genre_avg = df.groupby("genre")["rating"].mean()

    genre_avg.plot(kind="bar")
    plt.title("Average Rating by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Average Rating")
    plt.show()

# ---------------- GUI ----------------

root = Tk()
root.title("Movie Collection & Rating Analyzer")
root.geometry("500x650")

Label(root, text="Movie Title").pack()
title_entry = Entry(root)
title_entry.pack()

Label(root, text="Release Year").pack()
year_entry = Entry(root)
year_entry.pack()

Label(root, text="Genre").pack()
genre_entry = Entry(root)
genre_entry.pack()

Label(root, text="Rating (1-10)").pack()
rating_entry = Entry(root)
rating_entry.pack()

Button(root, text="Add Movie", command=add_movie).pack(pady=5)
Button(root, text="View Movies", command=view_movies).pack(pady=5)
Button(root, text="Show Top Rated Movie", command=show_top_movie).pack(pady=5)
Button(root, text="Show Genre Analysis Graph", command=show_graph).pack(pady=5)

result_label = Label(root, text="")
result_label.pack()

output = Text(root, height=15)
output.pack()

root.mainloop()