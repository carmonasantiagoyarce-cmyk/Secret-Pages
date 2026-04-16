from flask import Flask, redirect, render_template,request

app=Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")
@app.route("/segunda")
def segunda():
    return render_template("segunda.html")
@app.route("/formResult",methods=["GET", "POST"])
def form():
    if request.method=="POST":
        button1=request.form.get("button1")
        button2=request.form.get("button2")
        print(button1,button2)
        if button1:
            return render_template("form.html")
        if button2:
            return render_template("form1.html")

app.run(debug=True)