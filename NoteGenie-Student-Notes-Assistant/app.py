
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Store the notes during the current application session
student_notes = ""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/process", methods=["POST"])
def process_notes():
    global student_notes

    data = request.get_json()
    action = data.get("action", "")
    text = data.get("text", "").strip()

    if action == "add":
        if not text:
            return jsonify({"response": "Please enter your notes."})

        student_notes = text
        return jsonify({
            "response": "Your notes have been added successfully!"
        })

    if not student_notes:
        return jsonify({
            "response": "Please add your notes first."
        })

    sentences = [
        sentence.strip()
        for sentence in student_notes.split(".")
        if sentence.strip()
    ]

    if action == "view":
        result = student_notes

    elif action == "summary":
        result = ". ".join(sentences[:3])
        if result:
            result += "."
        else:
            result = "No notes available to summarize."

    elif action == "points":
        words = student_notes.split()
        important_words = []

        for word in words:
            clean_word = word.strip(".,!?").lower()

            if len(clean_word) > 5 and clean_word not in important_words:
                important_words.append(clean_word)

        result = "Important words:\n" + "\n".join(
            "- " + word for word in important_words[:10]
        )

    elif action == "ask":
        if not text:
            result = "Please enter a question."
        else:
            keywords = [
                word.lower().strip(".,!?")
                for word in text.split()
                if len(word) > 3
            ]

            matching_sentences = []

            for sentence in sentences:
                if any(
                    keyword in sentence.lower()
                    for keyword in keywords
                ):
                    matching_sentences.append(sentence)

            if matching_sentences:
                result = ". ".join(matching_sentences) + "."
            else:
                result = "I couldn't find an answer in your notes."

    elif action == "quiz":
        if sentences:
            result = "Revision questions:\n"

            for index, sentence in enumerate(sentences[:5], start=1):
                result += f"\n{index}. Explain: {sentence}."
        else:
            result = "Please add some notes first."

    else:
        result = "Invalid action. Please try again."

    return jsonify({"response": result})


if __name__ == "__main__":
    app.run(debug=True)
