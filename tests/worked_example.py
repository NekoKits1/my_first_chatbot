# tests/worked_example.py
#
# WHAT THIS FILE IS
#   The results of the worked example (Google Doc, section 4) written out as
#   Python data. It contains NO functions and NO project code: only the values
#   our functions must produce for the 3 tiny texts in tests/ (d1.txt, d2.txt, d3.txt).
#
# WHY IT EXISTS
#   It lets Nancy (corpus side) and Audrey (question side) work at the same time
#   without waiting for each other:
#   - Audrey uses MATRIX, VOCABULARY, IDF_SCORES and FILES_NAMES below as if they
#     came from Nancy's tfidf_matrix() and compute_idf(), until Saturday.
#   - Nancy compares what her functions return on tests/ with the same values.
#
# HOW TO USE IT (run from the repo root)
#   from tests.worked_example import MATRIX, VOCABULARY, IDF_SCORES, FILES_NAMES
#   Then compare your results with the EXPECTED_... values, rounded to 3 decimals:
#       round(my_value, 3) == round(EXPECTED_..., 3)
#   On Saturday, replace this import with the real call:
#       matrix, vocabulary, files_names = tfidf_matrix(CLEANED_DIR)
#   The names and formats are the same, so nothing else changes.
#
# Do not change the values: if your result differs, the bug is in the code.

from math import log10

# The 3 texts (copies of tests/d1.txt, d2.txt, d3.txt)
#   d1.txt: "The nation loves the climate."
#   d2.txt: "The nation is strong."
#   d3.txt: "The climate is changing."

# ---------- Corpus side (what Nancy's functions return) ----------

FILES_NAMES = ["d1.txt", "d2.txt", "d3.txt"]  # always sorted

# Sorted list of unique words: row i of MATRIX is VOCABULARY[i]
VOCABULARY = ["changing", "climate", "is", "loves", "nation", "strong", "the"]

# count_words("the nation loves the climate")
EXPECTED_COUNT_D1 = {"the": 2, "nation": 1, "loves": 1, "climate": 1}

# compute_idf("./tests"): log10(number of texts / number of texts containing the word)
IDF_SCORES = {
    "changing": log10(3 / 1),  # 0.477
    "climate": log10(3 / 2),   # 0.176
    "is": log10(3 / 2),        # 0.176
    "loves": log10(3 / 1),     # 0.477
    "nation": log10(3 / 2),    # 0.176
    "strong": log10(3 / 1),    # 0.477
    "the": log10(3 / 3),       # 0
}

# tfidf_matrix("./tests"): words x files (Part I direction)
#            d1.txt  d2.txt  d3.txt
MATRIX = [
    [0.0,    0.0,    0.477],  # changing
    [0.176,  0.0,    0.176],  # climate
    [0.0,    0.176,  0.176],  # is
    [0.477,  0.0,    0.0],    # loves
    [0.176,  0.176,  0.0],    # nation
    [0.0,    0.477,  0.0],    # strong
    [0.0,    0.0,    0.0],    # the
]

# transpose(MATRIX): files x words (Part II direction), DOC_MATRIX[j] = vector of FILES_NAMES[j]
DOC_MATRIX = [
    [0.0,   0.176, 0.0,   0.477, 0.176, 0.0,   0.0],  # d1.txt
    [0.0,   0.0,   0.176, 0.0,   0.176, 0.477, 0.0],  # d2.txt
    [0.477, 0.176, 0.176, 0.0,   0.0,   0.0,   0.0],  # d3.txt
]

# Part I features on this mini corpus
EXPECTED_LEAST_IMPORTANT = ["the"]                          # feature 1
EXPECTED_HIGHEST_TFIDF = ["changing", "loves", "strong"]    # feature 2 (a tie: all of them)

# ---------- Question side (what Audrey's functions return) ----------

QUESTION = "Can you tell me if the climate is changing?"

# tokenize_question(QUESTION)
EXPECTED_TOKENS = ["can", "you", "tell", "me", "if", "the", "climate", "is", "changing"]

# words_in_corpus(EXPECTED_TOKENS, VOCABULARY)
EXPECTED_WORDS_IN_CORPUS = ["the", "climate", "is", "changing"]

# question_tfidf_vector(EXPECTED_TOKENS, VOCABULARY, IDF_SCORES), same order as VOCABULARY
EXPECTED_QUESTION_VECTOR = [0.477, 0.176, 0.176, 0.0, 0.0, 0.0, 0.0]

# cosine_similarity(DOC_MATRIX[j], EXPECTED_QUESTION_VECTOR) for d1, d2, d3
# (dot product 0.031 / 0.031 / 0.290, every norm 0.538)
EXPECTED_SIMILARITIES = [0.107, 0.107, 1.0]

# most_relevant_document(DOC_MATRIX, EXPECTED_QUESTION_VECTOR, FILES_NAMES)
EXPECTED_BEST_FILE = "d3.txt"

# Highest TF-IDF word of the question, then generate_answer("changing", "tests/d3.txt")
EXPECTED_KEY_WORD = "changing"
EXPECTED_SENTENCE = "The climate is changing."

# refine_answer(QUESTION, EXPECTED_SENTENCE)
# (the real chatbot uses French starters; this English one is only for the example)
EXPECTED_REFINED = "Yes, of course! The climate is changing."
