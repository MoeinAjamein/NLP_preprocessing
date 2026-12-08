# NLP Text Preprocessing Pipeline

A Python-based Natural Language Processing (NLP) script demonstrating fundamental text preprocessing techniques using the **NLTK** library. This project was developed as part of an NLP exercise.

## 📖 Overview

The script processes a raw text paragraph (containing personal information, numbers, units, emojis, and hashtags) and applies a full preprocessing pipeline. It highlights the correct handling of measurement units via Regular Expressions (Regex) and compares two root-finding techniques: **Stemming** and **Lemmatization**.

## ✨ Features & Workflow

1. **Regex Pre-processing:** Merges numbers with units (e.g., `170 cm` → `170cm`) using the `re` module.
2. **Sentence Splitting:** Breaks the text into sentences using `sent_tokenize`.
3. **Tokenization:** Splits sentences into words, punctuation, and emojis using `word_tokenize`.
4. **Text Cleaning:** Removes punctuation and non-ASCII characters (emojis) for morphological analysis.
5. **Stemming:** Reduces words to their structural root using `PorterStemmer` (e.g., `learning` → `learn`).
6. **Lemmatization:** Reduces words to their dictionary base form using `WordNetLemmatizer` with POS tagging (e.g., `solving` → `solve`).

## 🛠️ Prerequisites & Installation

- **Python 3.8+** 
- **NLTK** library

**Installation:**
```bash
pip install -r requirements.txt
```

### NLTK Datasets
The script automatically downloads required datasets on the first run. If you encounter a `LookupError`, run this in a Python terminal:

```python
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

## 🚀 Usage

Run the script from the project directory:
```bash
python main.py
```

## 📝 Example Input

```text
Hello! My name is Moein Ajamein, and I was born on November 25, 2004.
I am 170 cm tall and weigh 60 kg. You can reach me at moeinajamein@gmail.com.
I am an adventurous and open-minded person who is highly resourceful when solving problems.
My friends describe me as gregarious and witty. I love learning new things 🚀 and sharing bright ideas 💡.
My favorite emoji is 😕. #NLP #DataScience #AI
```

## 📤 Example Output (Snippet)

Notice how `170cm` and `60kg` are kept as single tokens, and how Lemmatization correctly converts `was` to `be` and `solving` to `solve`.

```text
--- 2. Tokenization ---
['Hello', '!', 'My', 'name', 'is', 'Moein', 'Ajamein', ',', 'and', 'I', 'was', 'born', 'on', 'November', '25', ',', '2004', '.', 'I', 'am', '170cm', 'tall', 'and', 'weigh', '60kg', '.', ...]

--- 3. Stemming ---
['hello', 'my', 'name', 'is', 'moein', 'ajamein', 'and', 'i', 'wa', 'born', 'on', 'novemb', '25', '2004', 'i', 'am', '170cm', 'tall', 'and', 'weigh', '60kg', ...]

--- 4. Lemmatization ---
['hello', 'my', 'name', 'is', 'moein', 'ajamein', 'and', 'i', 'be', 'bear', 'on', 'november', '25', '2004', 'i', 'be', '170cm', 'tall', 'and', 'weigh', '60kg', ...]
```

## 📌 Key Implementation Details

- **Regex Pattern:** `r'\b(\d+(?:\.\d+)?)\s*(cm|kg|g|m|mm|km|lb|lbs|ft|in|oz)\b'` matches a number followed by a unit (case-insensitive) and removes the space between them.
- **POS Tagging:** `pos_tag` maps Penn Treebank tags to WordNet-compatible tags to improve Lemmatization accuracy.
- **Emoji Filtering:** Non-ASCII characters are filtered out during cleaning to ensure pure textual analysis.