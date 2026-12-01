# My First Chatbot — Python for Databases

EFREI I2 NEW 2026/2027 · Pair project · Python (standard modules seen in class + `os`, `re`)
**Deadline and defense: Mon 7 Dec 2026** — code + .txt files + README.txt on Moodle before the session, defense during the session.

The program cleans 8 French presidential inauguration speeches, builds a TF-IDF matrix (one score per word and per speech), answers 5 questions about the corpus (Part I), then works as a chatbot: it turns a question into a TF-IDF vector, finds the most similar speech with cosine similarity, and answers with the first sentence of that speech containing the most important word of the question (Part II).

> This README is for the team: how the repo works and the names we all use.
> The full explanation of the project, with a worked example, is in our Google Doc (team plan).

> ⚠️ **Shared names — read section 4 before writing any code.**
> Our files call each other's functions and pass the same data around. Use **exactly** the names and data formats of section 4: don't rename, don't change a format, don't add your own version. Need a new shared name? Tell the other person first, then add it to section 4 in the same pull request.

---

## 1. Run it

```bash
python main.py      # menu: 1. Part I features, 2. chatbot mode
```

No installation needed: Python 3.10+ only. Run it from the repo root, next to `speeches/`.

---

## 2. Team

| Member | Codes | Files | Checked by | Issues |
|---|---|---|---|---|
| Nancy | File list, president names, cleaning into `cleaned/`; features 3, 4, 5; question tokens, answer sentence, polished answer | `cleaning.py`, `features.py` (3-5), `chatbot.py` (text side) | Audrey | #1, #3, #5 |
| Audrey | TF, IDF, transpose, TF-IDF matrix; features 1, 2; question vector, cosine similarity, best speech; both menus | `tfidf.py`, `features.py` (1-2), `chatbot.py` (maths side), `main.py` | Nancy | #2, #4, #6 |

**Checking:** Audrey checks Nancy's pull requests, Nancy checks Audrey's. Both of us write the README.txt for Moodle and prepare the defense (#7). Bonus only if Part II works (#8).

---

## 3. How the repo is organised

```
my_first_chatbot/
├── main.py          → the menus: temporary Part I menu, then the final 2-option menu (Audrey)
├── cleaning.py      → file list, president names and first names, lowercase + punctuation into cleaned/ (Nancy)
├── tfidf.py         → word counts (TF), IDF, transpose, TF-IDF matrix (Audrey)
├── features.py      → Part I features: 1-2 (Audrey), 3-5 with the French stop words (Nancy)
├── chatbot.py       → Part II: question tokens + answer sentence (Nancy), question vector + similarity (Audrey)
├── speeches/        → the 8 speeches given by the teacher (never modify)
├── cleaned/         → created by cleaning.py when the program runs (ignored by Git)
├── tests/           → the 3 tiny texts of the worked example (Google Doc, section 4)
└── .github/         → CI and pull request template
```

Each file starts with a short comment: who codes it, its issue, and the functions to write with their shared names. The code is ours to write.

---

## 4. Shared names (everyone uses exactly these)

### Data

| Name | Type | Example |
|---|---|---|
| `SPEECHES_DIR`, `CLEANED_DIR` | `str` | `"./speeches"`, `"./cleaned"` |
| `files_names` | `list` of file names, **always sorted** | `["Nomination_Chirac1.txt", "Nomination_Chirac2.txt", …]` |
| `PRESIDENT_FIRST_NAMES` | `dict {name: first name}` | `{"Chirac": "Jacques", "Giscard dEstaing": "Valéry", …}` |
| `vocabulary` | `list` of unique words, sorted; row `i` of the matrix is `vocabulary[i]` | `["a", "abord", …]` (about 1,681 words) |
| `idf_scores` | `dict {word: float}` | `{"nation": 0.176}` (worked example) |
| `matrix` | `list` of lists, **words × files** (Part I) | `matrix[i][j]` = TF-IDF of `vocabulary[i]` in `files_names[j]` |
| `doc_matrix` | `list` of lists, **files × words** = `transpose(matrix)` (Part II) | `doc_matrix[j]` = vector of speech `j` |
| `question_vector` | `list` of floats, length = `len(vocabulary)` | `[0, 0, 0, 0.176, 0.176, 0, 0.477]` (worked example) |
| `STOP_WORDS` | `list` of French stop words (in `features.py`) | `["le", "la", "les", "de", "et", …]` |
| `QUESTION_STARTERS` | `dict {question opening: answer opening}` (in `chatbot.py`), French keys | `{"Comment": "Après analyse du texte, ", …}` |

### Functions

| Function | Returns | File |
|---|---|---|
| `list_of_files(directory, extension)` | `files_names` (sorted) | `cleaning.py` |
| `extract_president_name(filename)` | `"Chirac"`, `"Giscard dEstaing"`… | `cleaning.py` |
| `president_names(files_names)` | list without duplicates | `cleaning.py` |
| `display_presidents(files_names)` | — (prints) | `cleaning.py` |
| `lowercase_files(SPEECHES_DIR, CLEANED_DIR)` | — (writes `cleaned/`) | `cleaning.py` |
| `remove_punctuation(text)` | text with ' ’ and - replaced by a space, accents kept | `cleaning.py` |
| `clean_punctuation_files(CLEANED_DIR)` | — (rewrites `cleaned/`) | `cleaning.py` |
| `count_words(text)` | `dict {word: count}` | `tfidf.py` |
| `compute_idf(directory)` | `idf_scores` | `tfidf.py` |
| `transpose(matrix)` | transposed matrix (our own, no predefined function) | `tfidf.py` |
| `tfidf_matrix(directory)` | `matrix, vocabulary, files_names` | `tfidf.py` |
| `least_important_words(matrix, vocabulary)` | list of words (score 0 everywhere) | `features.py` |
| `highest_tfidf_words(matrix, vocabulary)` | list of words (all ties) | `features.py` |
| `chirac_top_words(CLEANED_DIR)` | list of words (without `STOP_WORDS`) | `features.py` |
| `nation_mentions(CLEANED_DIR)` | list of presidents, top president | `features.py` |
| `climate_ecology(CLEANED_DIR)` | `dict {president: "climate" / "ecology" / "both"}` | `features.py` |
| `tokenize_question(question)` | list of words (same cleaning as the corpus) | `chatbot.py` |
| `words_in_corpus(question_words, vocabulary)` | list of words in both | `chatbot.py` |
| `question_tfidf_vector(question_words, vocabulary, idf_scores)` | `question_vector` | `chatbot.py` |
| `dot_product(a, b)`, `vector_norm(a)` | `float` | `chatbot.py` |
| `cosine_similarity(a, b)` | `float` (0 if a norm is 0) | `chatbot.py` |
| `most_relevant_document(doc_matrix, question_vector, files_names)` | file name in `cleaned/` | `chatbot.py` |
| `speech_file_for(cleaned_name)` | path of the same file in `speeches/` | `chatbot.py` |
| `generate_answer(word, speech_path)` | first sentence (between two full stops) containing the word | `chatbot.py` |
| `refine_answer(question, answer)` | polished answer | `chatbot.py` |
| `part1_menu()`, `main()` | — (menus) | `main.py` |

**Rule:** computing functions **return** their result; only the `display_…` functions and the menus print. Need a new shared function or name? Tell the other person first, then add it here.

---

## 5. Who waits for whom

Nobody has to wait to start: if what you need isn't merged yet, test on the 3 files of `tests/` or type the worked-example values (Google Doc, section 4) by hand, then replace them with the real call once it is on `main`.

| What | Made by | Needed by | Until it is merged, use | Merge by |
|---|---|---|---|---|
| `cleaned/` (`lowercase_files`, `clean_punctuation_files`) | Nancy | Audrey (`compute_idf`, `tfidf_matrix`) | the files of `tests/` | Tue 1 Dec |
| `count_words`, `tfidf_matrix` | Audrey | Nancy (features 3, 4, 5) | the counts of the worked example | Wed 2 Dec |
| `tokenize_question`, `words_in_corpus` | Nancy | Audrey (`question_tfidf_vector`) | a list of words typed by hand | Wed 2 Dec |
| features 3, 4, 5 | Nancy | Audrey (Part I menu) | the menu with features 1, 2 only | Thu 3 Dec |
| `most_relevant_document` | Audrey | Nancy (`generate_answer`) | a fixed file name and word | Sat 5 Dec, 12:00 |
| `refine_answer` | Nancy | Audrey (final menu) | the raw answer | Sat 5 Dec, 15:00 |

**Merge order:** `cleaning.py` → `tfidf.py` → `features.py` → `chatbot.py` → `main.py`. Code frozen **Sun 6 Dec, 18:00**.

---

## 6. Writing rules

| What | Rule | Example |
|---|---|---|
| Functions and variables | `snake_case`, in English, clear names | `compute_idf`, `question_words` |
| Functions | start with a verb | `count_words()`, `generate_answer()` |
| Constants | `UPPER_SNAKE_CASE` | `STOP_WORDS`, `CLEANED_DIR` |
| Each function | one-line docstring saying what it does | `"""Return a dict mapping each word to its count."""` |
| Opening files | always `encoding="utf-8"` (é, è, à, ç, ’ in the speeches) | `open(path, encoding="utf-8")` |
| French content | stop words, keywords and test questions in French | `"climat"`, `"écologie"`, `"Comment une nation…"` |
| Libraries | standard modules seen in class, `os`, `re` only | no nltk, no sklearn |

---

## 7. How we work with Git

- `main` always works and is protected: code arrives only through a **pull request approved by the other member**, with the CI passing.
- One short branch per task, from the latest `main`, named `firstname/task`: `nancy/cleaning`, `audrey/idf`. Deleted after merge.
- Commit messages: `type(file): what changed` — `feat(tfidf): compute idf`, `fix(cleaning): keep accents`, `test: add worked example check`.

**For each task**

1. Take your issue on the board, move it to *In progress*.
2. `git checkout main && git pull`, then `git checkout -b firstname/task`.
3. Code in your own part. Check your results against the worked example (`tests/` and Google Doc, section 4).
4. `git push -u origin firstname/task`, open a pull request with `Closes #n`, add the other member as reviewer.
5. The reviewer runs `python main.py`, goes through the pull request checklist, makes sure they can explain the code, approves and merges.

**CI (GitHub Actions)** runs on every pull request: it checks that every `.py` file compiles. If it is red, the pull request can't be merged.

---

## 8. Tests

- `tests/` holds the 3 tiny texts of the worked example: D1 "The nation loves the climate.", D2 "The nation is strong.", D3 "The climate is changing."
- Expected results (IDF, TF-IDF matrix, cosine similarities, final answer) are in the Google Doc, section 4. Your functions must give the same numbers (rounded to 3 decimals).
- On the real corpus, the vocabulary must have about **1,681 words**. A very different number means the cleaning has a problem.
