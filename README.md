# my_first_chatbot

Python for Databases project (EFREI 2026-2027), pair project by **Nancy** and **Audrey**.

A chatbot that answers questions about 8 French presidential inauguration speeches using word counts (TF-IDF and cosine similarity). No AI, no text-processing libraries.

Team plan (full details): the Google Doc "My First Chatbot — Python for Databases — Team Plan".

**Deadline: Mon 7 Dec 2026** (Moodle submission + defense). Code frozen Sun 6 Dec, 18:00.

> ⚠️ **Shared names.** Use the function names, inputs and outputs below exactly as written. If you need to change one, tell the other person first and update this README in the same pull request. One renamed function is enough to break the chatbot.

---

## Repository structure

```
my_first_chatbot/
├── speeches/        the 8 speeches given by the teacher (never modify)
├── cleaned/         created by our code, ignored by Git
├── tests/           3 tiny files of the worked example (team doc, section 4)
├── cleaning.py      Nancy
├── tfidf.py         Audrey
├── features.py      Audrey (features 1, 2) + Nancy (features 3, 4, 5)
├── chatbot.py       Nancy (text side) + Audrey (maths side)
├── main.py          Audrey (menus)
└── README.md
```

## Who has what

| Issue | Part | Owner | Checked by |
|---|---|---|---|
| #1 | Part I basics: file list, names, cleaning | Nancy | Audrey |
| #2 | Part I basics: TF, IDF, transpose, TF-IDF matrix | Audrey | Nancy |
| #3 | Features 3, 4, 5 | Nancy | Audrey |
| #4 | Features 1, 2 + temporary menu | Audrey | Nancy |
| #5 | Chatbot text side | Nancy | Audrey |
| #6 | Chatbot maths side + final menu | Audrey | Nancy |
| #7 | README.txt for Moodle + defense prep | both | both |
| #8 | Bonus | both | both |

---

## Shared names

### Shared data

| Name | What it is |
|---|---|
| `SPEECHES_DIR` | `"./speeches"` |
| `CLEANED_DIR` | `"./cleaned"` |
| `files_names` | list of file names, **always sorted** |
| `vocabulary` | sorted list of unique words; row `i` of the matrix is `vocabulary[i]` |
| `idf_scores` | dict word → IDF |
| `matrix` | list of lists, words × files (Part I) |
| `STOP_WORDS` | list of French stop words, in `features.py` |
| `QUESTION_STARTERS` | dict question opening → answer opening, in `chatbot.py` (French keys) |

### Functions

| File | Function | Takes | Returns | Owner |
|---|---|---|---|---|
| cleaning.py | `list_of_files` | directory, extension | sorted list of file names | Nancy |
| cleaning.py | `extract_president_name` | file name | `"Chirac"`, `"Giscard dEstaing"`... | Nancy |
| cleaning.py | `PRESIDENT_FIRST_NAMES` | (dict) | name → first name | Nancy |
| cleaning.py | `president_names` | files_names | list without duplicates | Nancy |
| cleaning.py | `display_presidents` | files_names | nothing (prints) | Nancy |
| cleaning.py | `lowercase_files` | SPEECHES_DIR, CLEANED_DIR | nothing (writes cleaned/) | Nancy |
| cleaning.py | `remove_punctuation` | text | text without punctuation | Nancy |
| cleaning.py | `clean_punctuation_files` | CLEANED_DIR | nothing (rewrites cleaned/) | Nancy |
| tfidf.py | `count_words` | text | dict word → count | Audrey |
| tfidf.py | `compute_idf` | directory | idf_scores | Audrey |
| tfidf.py | `transpose` | matrix | transposed matrix | Audrey |
| tfidf.py | `tfidf_matrix` | directory | matrix, vocabulary, files_names | Audrey |
| features.py | `least_important_words` | matrix, vocabulary | list of words | Audrey |
| features.py | `highest_tfidf_words` | matrix, vocabulary | list of words | Audrey |
| features.py | `chirac_top_words` | CLEANED_DIR | list of words | Nancy |
| features.py | `nation_mentions` | CLEANED_DIR | list of presidents, top president | Nancy |
| features.py | `climate_ecology` | CLEANED_DIR | dict president → "climate" / "ecology" / "both" | Nancy |
| chatbot.py | `tokenize_question` | question | list of words | Nancy |
| chatbot.py | `words_in_corpus` | question_words, vocabulary | list of words in both | Nancy |
| chatbot.py | `question_tfidf_vector` | question_words, vocabulary, idf_scores | vector of length M | Audrey |
| chatbot.py | `dot_product` | a, b | number | Audrey |
| chatbot.py | `vector_norm` | a | number | Audrey |
| chatbot.py | `cosine_similarity` | a, b | number | Audrey |
| chatbot.py | `most_relevant_document` | doc_matrix (files × words), question_vector, files_names | file name in cleaned/ | Audrey |
| chatbot.py | `speech_file_for` | cleaned file name | path of the same file in speeches/ | Nancy |
| chatbot.py | `generate_answer` | word, speech file path | first sentence containing the word | Nancy |
| chatbot.py | `refine_answer` | question, answer | polished answer | Nancy |
| main.py | `part1_menu`, `main` | nothing | runs the menus | Audrey |

---

## Conventions

- Python only. Standard modules seen in class, `os` and `re`. No nltk, sklearn or ready-made transpose.
- Always open files with `encoding="utf-8"` (the speeches contain é, è, à, ç, ’).
- Always sort `files_names`, so column `j` of the matrix is always the same file.
- The speeches are in **French**: stop words, keywords (`climat`, `écologie`, `nation`) and test questions must be French.
- Each function has a short comment saying what it takes and returns. Clear variable names.
- Each code file starts with a header comment (owner, issue, shared names). Keep it up to date.

## Git workflow

1. Get the latest version: `git checkout main` then `git pull`.
2. Create your branch: `git checkout -b firstname/task` (for example `nancy/cleaning`, `audrey/idf`).
3. Commit small and often, push your branch, open a pull request with `Closes #N` in the description.
4. The other person reviews and approves. CI (job `check`) must be green.
5. Merge, then move the issue on the project board.

Never push straight to `main`: it is protected (pull request + 1 approval).

Project board columns: **Todo → In progress → In review → Done**.

## How to run

From the repository root:

```
python main.py
```
