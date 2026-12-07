from flask import flask

@app.route("/profile")
def profile():
    return "profile"

@app.route("/loan")
def loan():
    return "loan tracking"

@app.route("/admin")
def admin():
    return "Admin Control"    

@app.route("/emi")
def emi():
    return "emi plan"

if __name__=="__main__":
    app.run(debug=true)
