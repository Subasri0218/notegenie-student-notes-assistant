import re
from collections import Counter
from pathlib import Path

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "is", "it", "its", "of", "on", "or", "that",
    "the", "this", "to", "was", "were", "will", "with", "which", "what",
    "when", "where", "who", "why", "how", "about", "into", "their",
    "there", "these", "those", "than", "then", "them", "they", "you",
    "your", "we", "our", "can", "could", "should", "would", "do", "does",
    "did", "not", "but", "if", "also", "such", "each", "other", "more",
    "most", "some", "any", "all", "being", "been", "through", "using"
}


def clean_words(text):
    """Return useful lowercase words from a text."""
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text.lower())
    return [word for word in words if word not in STOP_WORDS and len(word) > 2]


def split_sentences(text):
    """Split text into simple sentence units."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def get_keywords(text, limit=8):
    """Find frequently used meaningful words."""
    words = clean_words(text)
    counts = Counter(words)
    return [word for word, _ in counts.most_common(limit)]


def summarize_notes(text, sentence_limit=3):
    """Create an extractive summary by selecting sentences with useful keywords."""
    sentences = split_sentences(text)
    if not sentences:
        return "I couldn't find any sentences to summarize."

    if len(sentences) <= sentence_limit:
        return " ".join(sentences)

    keywords = set(get_keywords(text, limit=12))
    scored = []

    for index, sentence in enumerate(sentences):
        sentence_words = clean_words(sentence)
        score = sum(1 for word in sentence_words if word in keywords)
        scored.append((score, index, sentence))

    selected = sorted(scored, key=lambda item: (-item[0], item[1]))[:sentence_limit]
    selected.sort(key=lambda item: item[1])
    return " ".join(sentence for _, _, sentence in selected)


def extract_key_points(text, limit=6):
    """Display sentences that contain the most frequent topic words."""
    sentences = split_sentences(text)
    if not sentences:
        return []

    keywords = set(get_keywords(text, limit=10))
    scored = []

    for index, sentence in enumerate(sentences):
        sentence_words = clean_words(sentence)
        score = sum(1 for word in sentence_words if word in keywords)
        scored.append((score, index, sentence))

    selected = sorted(scored, key=lambda item: (-item[0], item[1]))[:limit]
    selected.sort(key=lambda item: item[1])
    return [sentence for _, _, sentence in selected]


def answer_from_notes(question, text):
    """Find the note sentence with the strongest word overlap with the question."""
    question_words = set(clean_words(question))
    if not question_words:
        return "Please ask a question using a few meaningful keywords."

    sentences = split_sentences(text)
    best_sentence = ""
    best_score = 0

    for sentence in sentences:
        sentence_words = set(clean_words(sentence))
        score = len(question_words.intersection(sentence_words))
        if score > best_score:
            best_score = score
            best_sentence = sentence

    if best_score == 0:
        return "I couldn't find a matching answer in your notes. Try using keywords from the material."

    return best_sentence


def make_revision_questions(text, limit=5):
    """Create simple revision prompts from selected note sentences."""
    points = extract_key_points(text, limit=limit)
    questions = []

    for sentence in points:
        words = clean_words(sentence)
        if words:
            topic = max(words, key=lambda word: len(word))
            questions.append(f"What do your notes explain about '{topic}'?")

    return questions


def read_multiline_notes():
    print("\nPaste or type your notes below.")
    print("When you finish, type END on a new line.")
    lines = []

    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    return "\n".join(lines).strip()


def show_menu():
    print("\n========== NOTEGEnIE ==========")
    print("1. Add or replace notes")
    print("2. View current notes")
    print("3. Summarize notes")
    print("4. Show important points")
    print("5. Ask a question about notes")
    print("6. Generate revision questions")
    print("7. Save notes to a text file")
    print("8. Load notes from a text file")
    print("9. Exit")


def main():
    notes = ""
    print("Welcome to NoteGenie!")
    print("Your simple Python study assistant.")

    while True:
        show_menu()
        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            notes = read_multiline_notes()
            if notes:
                print("Notes added successfully.")
            else:
                print("No notes were entered.")

        elif choice == "2":
            print("\n--- CURRENT NOTES ---")
            print(notes if notes else "No notes available. Add notes first.")

        elif choice in {"3", "4", "5", "6"}:
            if not notes:
                print("Please add or load notes first.")
                continue

            if choice == "3":
                print("\n--- SUMMARY ---")
                print(summarize_notes(notes))

            elif choice == "4":
                print("\n--- IMPORTANT POINTS ---")
                for number, point in enumerate(extract_key_points(notes), start=1):
                    print(f"{number}. {point}")

            elif choice == "5":
                question = input("Ask a question about your notes: ").strip()
                print("\nNoteGenie:", answer_from_notes(question, notes))

            elif choice == "6":
                print("\n--- REVISION QUESTIONS ---")
                for number, question in enumerate(make_revision_questions(notes), start=1):
                    print(f"{number}. {question}")

        elif choice == "7":
            if not notes:
                print("There are no notes to save.")
                continue

            filename = input("Enter a filename (example: biology.txt): ").strip()
            if not filename:
                print("Filename cannot be empty.")
                continue
            if not filename.lower().endswith(".txt"):
                filename += ".txt"

            try:
                Path(filename).write_text(notes, encoding="utf-8")
                print(f"Notes saved to {filename}")
            except OSError as error:
                print(f"Could not save the file: {error}")

        elif choice == "8":
            filename = input("Enter the text filename to load: ").strip()
            try:
                notes = Path(filename).read_text(encoding="utf-8")
                print(f"Notes loaded from {filename}")
            except OSError:
                print("File not found or could not be opened.")

        elif choice == "9":
            print("Thank you for studying with NoteGenie. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 9.")


if __name__ == "__main__":
    main()
