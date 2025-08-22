from flask import Flask, request, send_file
from video import generate_video
import tempfile

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    match_id = data.get("match_id")
    
    filename = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
    generate_video(match_id, filename)
    
    return send_file(filename, as_attachment=True, download_name="resume_match.mp4")

@app.route("/", methods=["GET"])
def home():
    return "API TikTok Foot Generator est en ligne ⚽🔥"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
