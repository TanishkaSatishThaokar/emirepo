from flask import flask
@app.route("/")
def home():
    return "EMI App"
@app.route("/health")
def health():
    return "Active"
@app.route("/repayment")
def repayment():
    return "Repayment"
@app.route("/emiplan")
def emiplan():
    return "EMI plan"
@app.route("/profile")
def profile():
    return "profile"
@app.route("/admin")
def admin():
    return "admin"


if __name__=="__main__":
    app.run(debug=True)