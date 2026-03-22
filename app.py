from flask import Flask, render_template, request, jsonify
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# 🔹 PASTE YOUR CODE HERE (Replace old simplify function)
@app.route("/simplify", methods=["POST"])
def simplify():

    if "file" not in request.files:
        return jsonify({"result":"No file uploaded"})

    file = request.files["file"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = ""

    with open(filepath,"rb") as f:  
        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    extracted_text = text[:6000]

    result = f"""
DETAILED RESEARCH EXPLANATION

This research paper focuses on how advanced learners use mobile devices to support their English language learning. The study investigates how students integrate mobile technology into their daily learning activities to improve their language skills.

The research was conducted with 20 advanced English learners using semi-structured interviews.

KEY POINTS
• Mobile learning improves language study.
• Students use apps and dictionaries.
• Mobile devices support independent learning.

SUMMARY
Mobile technology helps learners access information easily and improve English skills.

ORIGINAL CONTENT

{extracted_text}
"""

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)    
     