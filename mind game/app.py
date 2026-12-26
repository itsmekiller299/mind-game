from flask import ( Flask, redirect,render_template,request,send_from_directory,
)
import random

app = Flask(__name__, template_folder=".")

level_ranges = {
    1: (1, 10),
    2: (1, 50),
    3: (1, 100),
    4: (1, 200),
}

level = 1
attempts = 0
score = 0
secret_number = random.randint(*level_ranges[level])


@app.route("/", methods=["GET", "POST"])
def mind_game():
    global level, attempts, score, secret_number

    message = None

    if request.method == "POST":
        attempts += 1

        try:
            guess = int(request.form["guess"])
        except (KeyError, ValueError):
            message = "Please enter a whole number."
        else:
            if guess == secret_number:
                score += level * 10

                if level < max(level_ranges):
                    level += 1
                    secret_number = random.randint(*level_ranges[level])
                    attempts = 0
                    message = f"Correct! Welcome to level {level}."
                else:
                    attempts = 0
                    message = "Congratulations! You completed every level."
            else:
                message = "Wrong guess. Try again."

    return render_template(
        "mind.html",
        message=message,
        level=level,
        attempts=attempts,
        score=score,
        secret_range=level_ranges[level],
    )


@app.route("/reset")
def reset_game():
    global level, attempts, score, secret_number

    level = 1
    attempts = 0
    score = 0
    secret_number = random.randint(*level_ranges[level])

    return redirect("/")


@app.route("/style.css")
def stylesheet():
    return send_from_directory(".", "style.css")


@app.route("/img/<path:filename>")
def image(filename):
    return send_from_directory("img", filename)


if __name__ == "__main__":
    app.run(debug=False, port=5001)