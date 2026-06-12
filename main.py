from flask import Flask, render_template, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)

chatbot = Chatbot(
    dataset_path="dataset/top_anime_dataset_v2.csv",
    intent_path="dataset/intent.json",
    template_path="dataset/template_respon.json",
    preprocessor_path="NLP/preprocessor.pkl",
    model_path="NLP/model.pkl",
    vectorizer_path="NLP/vectorizer.pkl",
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def handle_chat():
    try:
        input_user = request.json.get("message", "").strip()
                
        balasan = chatbot.chat(input_user)
        return jsonify({"reply": balasan})
    
    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Maaf, ada error nih"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)