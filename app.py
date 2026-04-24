from flask import Flask, render_template
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    network_output = subprocess.getoutput("python network.py")
    ids_output = subprocess.getoutput("python ids.py")
    scanner_output = subprocess.getoutput("python scanner.py")

    return render_template(
        "index.html",
        network=network_output,
        ids=ids_output,
        scanner=scanner_output
    )

if __name__ == "__main__":
    app.run(debug=True)