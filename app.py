from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_FORM = """
<h2>Mashup Web Application</h2>
<form method="post">
Singer Name: <input name="singer" required><br><br>
Number of Videos: <input name="videos" required><br><br>
Duration (sec): <input name="duration" required><br><br>
Email ID: <input name="email" required><br><br>
<button type="submit">Submit</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        singer = request.form["singer"]
        videos = request.form["videos"]
        duration = request.form["duration"]
        email = request.form["email"]

        return f"""
        <h3>Request Received Successfully!</h3>
        <p><b>Singer:</b> {singer}</p>
        <p><b>Videos:</b> {videos}</p>
        <p><b>Duration:</b> {duration}</p>
        <p><b>Email:</b> {email}</p>
        <p>Mashup generation logic is handled by Program 1.</p>
        """

    return render_template_string(HTML_FORM)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
