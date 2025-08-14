
from flask import Flask, render_template, request, session, redirect, url_for
from genai import ChatBot

app = Flask(__name__)
app.secret_key = "secret"
bots = {}



@app.route("/", methods=["GET", "POST"])
def index():
    if "user_id" not in session:
        session["user_id"] = str(len(bots) + 1)

    user_id = session["user_id"]
    if user_id not in bots:
        bots[user_id] = ChatBot()

    bot = bots[user_id]

    # Handle POST request (when the user sends a message)
    if request.method == "POST":
        user_msg = request.form["message"]
        bot_reply = bot.process(user_msg)

        # Pass the user message and bot reply to the template directly
        return render_template("index.html",
                               chat=bot.get_chat(),
                               response=bot_reply,
                               bot_summary=bot.get_summary())
    
    # Handle GET request (when the page is loaded)
    else:
        return render_template("index.html",
                               chat=bots[user_id].get_chat(),
                               bot_summary=bots[user_id].get_summary())



@app.route("/reset")
def reset():
    user_id = session.get("user_id")
    if user_id in bots:
        del bots[user_id]
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
