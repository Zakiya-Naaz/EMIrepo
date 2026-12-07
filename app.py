from flask import flask

@app.route("/profile")
def profile():
    return "profile"

@app.route("/health")
def health():
    return "Active"

if __name__=="__main__":
    app.run(debug=true)
        