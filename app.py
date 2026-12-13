from flask import Flask, render_template, request
from PIL import Image
import io

app = Flask(__name__)
ALLOWED = {"png", "jpg", "jpeg"}

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        file = request.files.get("image")
        if not file or not file.filename or "." not in file.filename:
            result = {"error": "Choose a PNG or JPG image."}
        elif file.filename.rsplit(".", 1)[1].lower() not in ALLOWED:
            result = {"error": "Only PNG and JPG files are supported."}
        else:
            try:
                img = Image.open(io.BytesIO(file.read())).convert("RGB")
                result = {"message": "Image uploaded successfully. This demo does not interpret medical findings.",
                          "size": f"{img.width} × {img.height}", "format": "RGB"}
            except Exception:
                result = {"error": "The uploaded file could not be read as an image."}
    return render_template("index.html", title="RadiaSense", result=result)

if __name__ == "__main__":
    app.run(debug=True)
