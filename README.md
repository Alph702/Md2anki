# 📚 Md2Anki

Md2Anki is a simple web application that instantly converts your Markdown notes into Anki flashcard decks (`.apkg` files). It uses the Groq AI API to intelligently generate question-and-answer pairs from your notes, making it easy to create study decks for active recall.

## ✨ Features

-   **Simple Web Interface:** Easy-to-use drag-and-drop interface for uploading your Markdown files.
-   **AI-Powered:** Leverages the Groq API for fast and accurate flashcard generation.
-   **Anki Integration:** Generates `.apkg` files that can be directly imported into Anki.
-   **Lightweight:** Built with Flask and Tailwind CSS.

## 🚀 How It Works

1.  **Upload:** You provide a Markdown (`.md`) file through the web interface.
2.  **AI Conversion:** The content is sent to the Groq API, which analyzes the text and generates a structured JSON list of questions and answers.
3.  **Deck Generation:** The application uses the `genanki` library to create an Anki deck from the generated flashcards.
4.  **Download:** The final `.apkg` deck is sent back to your browser for you to download and import into Anki.

## 🛠️ Setup and Usage

Follow these steps to run Md2Anki on your local machine.

### Prerequisites

-   Python 3.7+
-   An Anki account and the Anki desktop application.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Md2anki.git
cd Md2anki
```

### 2. Create a Virtual Environment

It's recommended to use a virtual environment to manage dependencies.

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

You need a Groq API key to use this application.

1.  Get your free API key from the [Groq Console](https://console.groq.com/keys).
2.  Create a file named `.env` in the root of the project directory.
3.  Add your API key to the `.env` file like this:

    ```
    GROQ_API_KEY="your-groq-api-key"
    ```

### 5. Run the Application

```bash
flask run
```

The application will be available at `http://127.0.0.1:5000`.

### 6. Generate Your Deck

1.  Open your web browser and navigate to `http://127.0.0.1:5000`.
2.  Click the "Choose File" button and select your Markdown file.
3.  Click "Generate Deck".
4.  Your browser will download the `.apkg` file.
5.  Open Anki, go to `File > Import`, and select the downloaded deck.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

-   Powered by [Groq AI](https://groq.com/)
-   Made with [genanki](https://github.com/kerrickstaley/genanki)
-   Created by [Amanat Ali](https://github.com/Alph702)
