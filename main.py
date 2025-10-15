# @Author: Dhaval Patel Copyrights Codebasics Inc. and LearnerX Pvt Ltd.

from flask import Flask, render_template, request
from rag import process_urls, generate_answer

app = Flask(__name__)

# Home page
@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    answer = None
    sources = []

    if request.method == "POST":
        if "process_urls" in request.form:
            # Collect URLs from form
            urls = [request.form.get("url1"), request.form.get("url2"), request.form.get("url3")]
            urls = [url for url in urls if url]

            if len(urls) == 0:
                message = "You must provide at least one valid URL"
            else:
                # Process each URL and collect status updates
                status_list = []
                for status in process_urls(urls):
                    status_list.append(status)
                message = "<br>".join(status_list)

        elif "ask_question" in request.form:
            query = request.form.get("query")
            if query:
                try:
                    answer, sources = generate_answer(query)
                except RuntimeError:
                    message = "You must process URLs first"

    return render_template("index.html", message=message, answer=answer, sources=sources)


if __name__ == "__main__":
    app.run(debug=True)
