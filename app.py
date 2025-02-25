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
xyz
XYZ
if __name__=="__main__":
    app.run(debug=True)