from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    course = request.form["course"]

    students.append({
        "name": name,
        "course": course
    })

    return redirect("/students")


@app.route("/students")
def show_students():
    return render_template("students.html", students=students)


@app.route("/delete/<int:id>")
def delete(id):
    students.pop(id)
    return redirect("/students")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)