import os
import random
import json
import tempfile
from flask import Flask, render_template, request, send_file
from groq import Groq
import genanki
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY is not set in the .env file")

app = Flask(__name__)
client = Groq(api_key=GROQ_API_KEY)

# --- Anki Deck Generation ---
def generate_anki_deck(markdown_notes, deck_name):
    # Step 1: Generate flashcards with AI
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "> You are an AI that converts Markdown notes into flashcards for active recall learning.\n"
                    "> Output ONLY valid JSON in this exact format:\n"
                    "> [\n"
                    ">   {\"front\": \"Question text?\", \"back\": \"Answer text.\"},\n"
                    ">   {\"front\": \"Another Q?\", \"back\": \"Another A.\"}\n"
                    "> ]\n"
                    "Do not include any explanations or extra text."
                )
            },
            {"role": "user", "content": markdown_notes}
        ],
        temperature=0.7,
        max_completion_tokens=4096,
        top_p=1,
    )

    raw_output = completion.choices[0].message.content.strip()

    # Step 2: Parse JSON safely
    try:
        flashcards = json.loads(raw_output)
    except json.JSONDecodeError:
        # Try to extract JSON from messy output
        import re
        match = re.search(r"\[.*\]", raw_output, re.DOTALL)
        if not match:
            raise ValueError("AI output did not contain valid JSON")
        flashcards = json.loads(match.group(0))

    # Step 3: Normalize keys in case AI changes them
    normalized_cards = []
    for card in flashcards:
        front = card.get("front") or card.get("question") or card.get("Front") or ""
        back = card.get("back") or card.get("answer") or card.get("Back") or ""
        if front.strip() and back.strip():
            normalized_cards.append({"front": front.strip(), "back": back.strip()})

    if not normalized_cards:
        raise ValueError("No valid flashcards generated")

    # Step 4: Create Anki deck
    deck_id = random.randrange(1 << 30, 1 << 31)
    model_id = random.randrange(1 << 30, 1 << 31)

    my_model = genanki.Model(
        model_id,
        "AI Flashcard Model",
        fields=[{"name": "Question"}, {"name": "Answer"}],
        templates=[
            {
                "name": "Card 1",
                "qfmt": "<div style='text-align: center;'>{{Question}}</div>",
                "afmt": "{{FrontSide}}<hr id='answer'><div style='text-align: center;'>{{Answer}}</div>"
            }
        ],
        css="""
        .card {
            font-family: Arial;
            font-size: 20px;
            text-align: center;
        }
        """
    )

    my_deck = genanki.Deck(deck_id, deck_name)

    for card in normalized_cards:
        note = genanki.Note(
            model=my_model,
            fields=[card["front"], card["back"]]
        )
        my_deck.add_note(note)

    # Step 5: Save deck to temp file
    temp_path = os.path.join(tempfile.gettempdir(), f"{deck_name}.apkg")
    genanki.Package(my_deck).write_to_file(temp_path)
    return temp_path


# --- Routes ---
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        uploaded_file = request.files.get("file")
        if uploaded_file and uploaded_file.filename.endswith(".md"):
            filename_without_ext = os.path.splitext(uploaded_file.filename)[0]
            markdown_notes = uploaded_file.read().decode("utf-8")
            deck_path = generate_anki_deck(markdown_notes, filename_without_ext)
            return send_file(deck_path, as_attachment=True, download_name=f"{filename_without_ext}.apkg")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
