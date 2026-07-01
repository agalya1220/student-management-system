from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)

# load data
try:
    with open("students.json", "r") as f:
        students = json.load(f)
except:
    students = []

# HOME
@app.route("/")
def home():
    return render_template("index.html", students=students)

# ADD STUDENT
@app.route("/add", methods=["POST"])
def add_student():
    student = {
        "name": request.form["name"],
        "age": request.form["age"],
        "department": request.form["department"],
        "marks": request.form["marks"]
    }

    students.append(student)

    with open("students.json", "w") as f:
        json.dump(students, f)

    return redirect("/")

# DELETE STUDENT
@app.route("/delete/<int:index>")
def delete(index):
    students.pop(index)

    with open("students.json", "w") as f:
        json.dump(students, f)

    return redirect("/")

# EDIT (simple version)
@app.route("/edit/<int:index>")
def edit(index):
    student = students[index]
    return render_template("edit.html", student=student, index=index)

@app.route("/update/<int:index>", methods=["POST"])
def update(index):
    students[index] = {
        "name": request.form["name"],
        "age": request.form["age"],
        "department": request.form["department"],
        "marks": request.form["marks"]
    }

    with open("students.json", "w") as f:
        json.dump(students, f)

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)