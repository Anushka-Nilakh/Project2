from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate")
def calculate():

    exp = request.args.get("exp")

    try:

        result = eval(exp)
        return str(result)

    except:

        return "Error"

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=8080)