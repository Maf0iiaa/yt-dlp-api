from flask import Flask, request, send_file
import yt_dlp
import os
import uuid

app = Flask(__name__)

@app.route("/download", methods=["GET"])
def download():
    url = request.args.get("url")
    if not url:
        return "No URL Provided", 400

    file_id = str(uuid.uuid4())
    output = f"{file_id}.mp4"

    ydl_opts = {
        "format": "best[ext=mp4]",
        "outtmpl": output
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        return send_file(output, as_attachment=True)
    finally:
        if os.path.exists(output):
            os.remove(output)

app.run(host="0.0.0.0", port=10000)
