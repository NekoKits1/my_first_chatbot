# My First Chatbot — Python for Databases

EFREI I2 NEW 2026/2027 · Pair project · Python (standard modules seen in class + `os`, `re`)
**Submission: Sat 5 Dec 2026 by 20:00** on Moodle (code + .txt files + README.txt). Sunday is free: Moodle closes Sun 6 Dec, 23:59, safety net only. **Defense: Mon 7 Dec 2026**, during the session.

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

We work in **two independent halves**: the corpus side (speeches → numbers) and the question side (question → answer). They only meet through 4 shared names (`matrix`, `vocabulary`, `idf_scores`, `files_names`). Until Saturday, the question side uses the test values of `tests/worked_example.py` instead of the real matrix (section 8).

| Member | Codes | Files | Checked by | Issues |
|---|---|---|---|---|
| Nancy | **Corpus side**: file list, president names, cleaning into `cleaned/`; TF, IDF, TF-IDF matrix, transpose; features 3, 4, 5; `QUESTION_STARTERS` + `refine_answer` | `cleaning.py`, `tfidf.py`, `features.py` (3-5), `chatbot.py` (refine) | Audrey | #1, #2, #3 |
| Audrey | **Question side**: question tokens, question vector, dot product, norm, cosine, best speech, answer sentence; features 1, 2; both menus | `chatbot.py`, `features.py` (1-2), `main.py` | Nancy | #4, #5, #6 |

Each half has text work **and** maths work. **Checking:** Audrey checks all of Nancy's pull requests, Nancy checks all of Audrey's. That's how each of us learns the other half: we must both be able to explain the whole program at the defense. Together on Saturday: review, connection, README.txt, submission (#7). Bonus only if your half is done before Friday evening (#8).

---

## 3. How the repo is organised

```
my_first_chatbot/
├── main.py          → the menus: Part I menu, then the final 2-option menu with the chatbot loop (Audrey)
├── cleaning.py      → file list, president names and first names, lowercase + punctuation into cleaned/ (Nancy)
├── tfidf.py         → word counts (TF), IDF, TF-IDF matrix, transpose (Nancy)
├── features.py      → Part I features: 1-2 on the matrix (Audrey), 3-5 with the French stop words (Nancy)
├── chatbot.py       → Part II: question tokens, question vector, similarity, answer sentence (Audrey), polished answer (Nancy)
├── speeches/        → the 8 speeches given by the teacher (never modify)
├── cleaned/         → created by cleaning.py when the program runs (ignored by Git)
├── tests/           → the 3 tiny texts of the worked example + worked_example.py, their expected results (section 8)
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
| `question_key_word(question_vector, doc_vector, vocabulary)` | the question word with the highest TF-IDF **among the words present in the chosen speech** (improvement of the brief's rule) | `chatbot.py` |
| `speech_file_for(cleaned_name)` | path of the same file in `speeches/` | `chatbot.py` |
| `generate_answer(word, speech_path)` | first sentence (between two full stops) containing the word | `chatbot.py` |
| `refine_answer(question, answer)` | polished answer | `chatbot.py` |
| `prepare_corpus()` | `matrix, vocabulary, files_names, idf_scores, doc_matrix` (built once at startup) | `main.py` |
| `part1_menu(matrix, vocabulary, files_names)` | — (Part I menu) | `main.py` |
| `answer_question(question, vocabulary, files_names, idf_scores, doc_matrix)` | the polished answer, or "Je ne sais pas…" | `main.py` |
| `chatbot_mode(vocabulary, files_names, idf_scores, doc_matrix)` | — (question loop, `quit` to leave) | `main.py` |
| `main()` | — (main menu: Part I / chatbot / quit) | `main.py` |

**Rule:** computing functions **return** their result; only the `display_…` functions and the menus print. Need a new shared function or name? Tell the other person first, then add it here.

---

## 5. Who waits for whom

Almost nobody: the two halves are independent until Saturday.

| What | Made by | Needed by | Until it is merged, use | Merge by |
|---|---|---|---|---|
| `remove_punctuation` | Nancy | Audrey (`tokenize_question` must clean questions like the speeches) | `question.lower().split()` | Wed 2 Dec |
| `matrix`, `vocabulary`, `idf_scores`, `files_names` | Nancy | Audrey (features 1, 2, question vector, best speech) | `tests/worked_example.py` | Thu 3 Dec |
| `refine_answer` | Nancy | Audrey (final menu) | the raw answer | Fri 4 Dec |

**Both halves finished Friday 4 Dec evening.** Saturday 5 Dec: morning review and merge, midday plug the real matrix in place of the test values and test, afternoon README.txt, evening full test on a fresh clone and **submission on Moodle by 20:00**. Sunday is free.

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
- One short branch per task, from the latest `main`, named `firstname/task`: `nancy/cleaning`, `audrey/question-vector`. Deleted after merge.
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

### The 3 tiny texts

`tests/d1.txt` "The nation loves the climate.", `tests/d2.txt` "The nation is strong.", `tests/d3.txt` "The climate is changing." Small enough to check every number by hand (Google Doc, section 4).

### `tests/worked_example.py`: the expected results, ready to import

**What it is.** The results of the worked example written as Python data: the file names, the vocabulary, the IDF scores, the TF-IDF matrix (words × files and files × words), the question, its tokens, its vector, the similarities, the best file, the answer sentence and the polished answer. It contains **no functions and no project code**, only values.

**What it is for.**
1. **Working without waiting.** The question side (Audrey) imports `MATRIX`, `VOCABULARY`, `IDF_SCORES`, `FILES_NAMES` and uses them as if they came from `tfidf_matrix()` and `compute_idf()`. The names and formats are exactly the shared ones of section 4.
2. **Checking your code.** Each `EXPECTED_...` value is what one of our functions must return on `tests/`. Run your function, round to 3 decimals, compare.

**How to use it** (from the repo root):

```python
from tests.worked_example import MATRIX, VOCABULARY, IDF_SCORES, FILES_NAMES, EXPECTED_QUESTION_VECTOR

vector = question_tfidf_vector(question_words, VOCABULARY, IDF_SCORES)
print([round(x, 3) for x in vector] == EXPECTED_QUESTION_VECTOR)   # must print True
```

**On Saturday midday**, replace the import with the real call, nothing else changes:

```python
matrix, vocabulary, files_names = tfidf_matrix(CLEANED_DIR)
idf_scores = compute_idf(CLEANED_DIR)
```

⚠️ Never edit the values to make a test pass: if your result differs, the bug is in the code. And never submit code that still imports `tests.worked_example` in `main.py`.

### Real corpus

The vocabulary must have about **1,681 words**. A very different number means the cleaning has a problem.
