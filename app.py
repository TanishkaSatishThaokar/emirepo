from flask import flask
@app.route("/")
def home():
    return "EMI App"
@app.route("/healtcd264e4h")
def health():
    return "Active"
@app.route("/repayment")
def repayment():
    return "Repayment"
xyz
if __name__=="__main__":
    app.run(debug=True)