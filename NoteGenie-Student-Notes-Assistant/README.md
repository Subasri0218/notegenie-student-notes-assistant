# NoteGenie – Student Notes Assistant

NoteGenie is a beginner-friendly command-line study assistant built using core Python. It helps students work with their notes.

## Stage 1 features
- Add notes directly in the program
- View current notes
- Create a simple extractive summary
- Find important sentences
- Ask a question and find the closest matching sentence in the notes
- Generate revision prompts
- Save notes to a `.txt` file and load them later

## Technology
- Python 3.8+
- Built-in modules only: `re`, `collections`, and `pathlib`
- No API key, internet connection, external package, Flask, or database required

## Project structure
```text
NoteGenie-Student-Notes-Assistant/
├── notegenie.py
├── sample_notes.txt
├── README.md
└── .gitignore
```

## Run the project
1. Install Python 3.8 or newer.
2. Extract this ZIP file.
3. Open the extracted folder in VS Code.
4. Open the VS Code terminal.
5. Run:

   ```bash
   python notegenie.py
   ```

6. Choose option `1` to add notes, or option `8` to load `sample_notes.txt`.
7. When adding notes, type `END` on a new line to finish.

## Try it with the sample notes
Choose option `8`, then enter:
```text
sample_notes.txt
```
Then try options 3, 4, 5, and 6. For option 5, ask:
```text
What is machine learning?
```

## How it works
- `split_sentences()` separates the text into sentences.
- `clean_words()` removes common words that are not very useful for matching topics.
- `get_keywords()` counts meaningful words.
- `summarize_notes()` selects sentences that contain more of the common topic words. This is an extractive summary: it reuses sentences from the notes instead of writing new ones.
- `answer_from_notes()` finds the sentence with the greatest word overlap with the question.
- `make_revision_questions()` creates simple revision prompts from selected sentences.
- `pathlib` saves and loads notes as text files.

## Important limitation
Stage 1 is a rule-based Python study assistant, not a real AI model or LLM. It does not understand meaning like ChatGPT. Its answers depend on word matching, so it may miss a correct answer if the question uses very different words.

## Stage 2: planned LLM upgrade
The next version can connect to a real language model through an API. The LLM can generate natural summaries, explain topics, and answer questions more flexibly. We will keep the current Python interface and replace selected text-processing functions with model calls. A real API key should be stored in an environment variable and must never be committed to GitHub.

## GitHub upload
1. Sign in to GitHub and create a **public** repository named `notegenie-student-notes-assistant`.
2. Do not select "Add a README" when creating it, because this project already contains one.
3. Open the extracted project folder in VS Code.
4. Open Terminal > New Terminal.
5. Run these commands one at a time:

   ```bash
   git init
   git add .
   git commit -m "Build NoteGenie student notes assistant"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/notegenie-student-notes-assistant.git
   git push -u origin main
   ```

6. Replace `YOUR_USERNAME` with your actual GitHub username. For example, if your username is `Subasri0218`, use:

   ```bash
   git remote add origin https://github.com/Subasri0218/notegenie-student-notes-assistant.git
   ```

If Git says `remote origin already exists`, run `git remote -v` to inspect it. If it points to the wrong repository, run `git remote remove origin`, then add the correct remote again.

## Interview explanation
"NoteGenie is a Python-based student notes assistant. In the first version, I used text processing, keyword frequency, sentence scoring, and file handling to summarize notes and find relevant sentences. It is a rule-based prototype, not an LLM. My next planned enhancement is to integrate an LLM API for more natural summaries and context-aware answers."

## Possible future improvements
- Add a graphical web interface
- Generate multiple-choice quizzes
- Support PDF and DOCX files
- Add an LLM API for context-aware answers
- Add retrieval-augmented generation (RAG) for larger collections of notes
