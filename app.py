from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# Simple interest calculator
@app.route("/simple", methods=["GET", "POST"])
def simple():

    if request.method == "POST":

        principal = float(request.form["principal"])
        rate = float(request.form["rate"])
        years = int(request.form["years"])

        # Simple Interest Formula: A = P + Prt
        amount = principal + principal * (rate / 100) * years
        interest = amount - principal

        return render_template("simple.html", principal=principal, rate=rate, years=years, amount=amount, interest=interest)

    else:

        return render_template("simple.html")

# Compound interest calculator
@app.route("/compound", methods=["GET", "POST"])
def compound():

    if request.method == "POST":

        principal = float(request.form["principal"])
        rate = float(request.form["rate"])
        times = int(request.form["times"])
        years = int(request.form["years"])

        # Compound Interest Formula: A = P(1 + r/n)^(nt)
        amount = principal * (1 + rate / (100 * times)) ** (times * years)
        interest = amount - principal

        return render_template("compound.html", principal=principal, rate=rate, times=times, years=years, amount=amount, interest=interest)

    else:

        return render_template("compound.html")

# Continuous compound interest calculator
@app.route("/continuous", methods=["GET", "POST"])
def continuous():

    if request.method == "POST":

        principal = float(request.form["principal"])
        rate = float(request.form["rate"])
        years = int(request.form["years"])

        # Continuous Compound Interest Formula: A = Pe^(rt)
        amount = principal * 2.718281828 ** (( rate / 100) * years)
        interest = amount - principal

        return render_template("continuous.html", principal=principal, rate=rate, years=years, amount=amount, interest=interest)

    else:

        return render_template("continuous.html")

# Future value of a periodic investment calculator
@app.route("/future", methods=["GET", "POST"])
def future():

    if request.method == "POST":

        principal = float(request.form["principal"])
        rate = float(request.form["rate"])
        times = int(request.form["times"])
        years = int(request.form["years"])

        # Future Value Formula: A = (P((1 + r/n)^(nt) - 1))/(r/n)
        amount = (principal * ((1 + rate / (100 * times)) ** (times * years) - 1 )) / ( rate / (100 * times))
        # Interest: I = Pnt
        interest = amount - (principal * times * years)

        return render_template("future.html", principal=principal, rate=rate, times=times, years=years, amount=amount, interest=interest)

    else:

        return render_template("future.html")

# Present periodic investment for a future savings amount
@app.route("/present", methods=["GET", "POST"])
def present():

    if request.method == "POST":

        amount = float(request.form["amount"])
        rate = float(request.form["rate"])
        times = int(request.form["times"])
        years = int(request.form["years"])

        # Present Value Formula: P = (A*(r/n))/((1+(r/n))^(nt)-1)
        principal = (amount * (rate / (100 * times))) / ((1 + rate / (100 * times)) ** (times * years) - 1 )
        # Interest: I = Pnt
        interest = amount - (principal * times * years)

        return render_template("present.html", principal=principal, rate=rate, times=times, years=years, amount=amount, interest=interest)

    else:

        return render_template("present.html")

if __name__ == '__main__':
    app.run(debug=True)
