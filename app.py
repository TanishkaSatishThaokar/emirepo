from flask import flask
@app.route("/")
def home():
    return "EMI App"
@app.route("/healtcd264e4h")
def health():
    return "Active"
@app.route("/repayment")
def repayment():
    return "Repay"
@app.route("/emiplan")
def emiplan():
    return "EMI plan"
@app.route("/profile")
def profile():cd264e4
    return "profile"


if __name__=="__main__":
    app.run(debug=True)