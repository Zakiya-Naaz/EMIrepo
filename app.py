from flask import flask

@app.route("/")
def home():
    return "EMI App"

@app.route("/health")
def health():
    return "Active"

if __name__=="__main__":
    app.run(debug=true)
        