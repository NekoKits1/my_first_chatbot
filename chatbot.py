# chatbot.py
# Owners: Audrey = question side (issues #4 and #5) / Nancy = polished answer (issue #3)
# Audrey: tokenize_question, words_in_corpus, question_tfidf_vector, dot_product,
#   vector_norm, cosine_similarity, most_relevant_document, question_key_word,
#   speech_file_for, generate_answer
# Nancy: QUESTION_STARTERS, refine_answer
# Test: python chatbot.py (checks the functions on the 3 tiny texts of tests/)

import re
import math
import os

from cleaning import SPEECHES_DIR

# Dictionnaire des formules d'introduction selon le début de la question
QUESTION_STARTERS = {
    "comment": "Après analyse du texte, ",
    "pourquoi": "Parce que, ",
    "peux-tu": "Oui, bien sûr ! ",
    "peux tu": "Oui, bien sûr ! ",
    "pouvez vous": "Oui, bien sûr ! ",
    "pouvez-vous": "Oui, bien sûr ! ",
    "est-ce que": "D'après les textes, ",
    "est ce que": "D'après les textes, ",
    "qui": "D'après les textes, ",
    "quand": "D'après les textes, ",
    "où": "D'après les textes, ",
    "quel": "D'après les textes, ",
    "quelle": "D'après les textes, ",
}


# Rôle : rendre la réponse plus naturelle avec une majuscule, un point et une formule d'intro
def refine_answer(question, answer):
    """Return a polished version of the raw answer."""
    if answer == "I don't know":
        return "Je ne sais pas répondre à cette question."

    # Chercher si la question commence par un mot clé connu
    question_lower = question.lower()
    starter = ""
    for key, value in QUESTION_STARTERS.items():
        if question_lower.startswith(key):
            starter = value
            break

    # Mettre une majuscule au début de la réponse et un point à la fin
    answer = answer.strip()
    if starter:
        answer = starter + answer[0].lower() + answer[1:]
    else:
        answer = answer[0].upper() + answer[1:]

    if not answer.endswith("."):
        answer += "."

    return answer



#-----AUDREY's part------

#cleaning word of a question
def tokenize_question(question):
    """Return the list of clean words of a question, cleaned like the speeches."""
    question = question.lower() #pull out lowercase
    question = re.sub(r"[^\w\s]", " ", question) #remove the punctuation
    question_words = question.split() #make the result as a list
    return question_words


def words_in_corpus(question_words, vocabulary):
    """just here to detect matching word with the vocabulary"""
    words = []
    for word in question_words:
        if word in vocabulary:
            words.append(word)
    return words


#make sure that the vector of the question will be on the same format that the sentences one
def question_tfidf_vector(question_words, vocabulary, idf_scores):
    """Return the TF-IDF vector of the question, one number per vocabulary word."""
    vector = []
    for word in vocabulary:
        tf = question_words.count(word)           # 0 if the word isn't in the question
        vector.append(tf * idf_scores[word])
    return vector


#take 2 lists of numbers (the speech and the question) and say how much they "agree": multiply them position by position, then add everything
def dot_product(list_a, list_b):
    """Return the dot product of two vectors of the same length."""
    total = 0
    for i in range(len(list_a)):        # i = 0, 1, 2, ... one position at a time
        total += list_a[i] * list_b[i]       # multiply the two numbers at this position, add to the total
    return total


#the length of a vector: we need it to normalize, so that long speeches don't win just because they are long
def vector_norm(list_a):
    """Return the length (norm) of a vector."""
    total = 0
    for x in list_a:  # each number of the vector
        total += x * x  # its square, added to the total
    return math.sqrt(total)  # square root of the sum


#we just compute the real percentage of similarity between the question and the actual speech
def cosine_similarity(a, b):
    """Return the cosine similarity of two vectors (0 if one of them is all zeros)."""
    norm_a = vector_norm(a)
    norm_b = vector_norm(b)
    if norm_a == 0 or norm_b == 0: # empty vector: no similarity, and no division by zero
        return 0
    return dot_product(a, b) / (norm_a * norm_b)


#compare the question with all the speeches and return the name of the closest speech
def most_relevant_document(doc_matrix, question_vector, files_names):
    """Return the name of the speech whose vector is closest to the question."""
    best_score = -1
    best_file = ""
    for i in range(len(files_names)):
        score = cosine_similarity(question_vector, doc_matrix[i])
        if score > best_score:
            best_score = score
            best_file = files_names[i]
    return best_file


def question_key_word(question_vector, doc_vector, vocabulary):
    """Return the question word with the highest TF-IDF that also appears in the chosen speech."""
    best_score = 0
    best_word = ""
    for i in range(len(vocabulary)):
        if doc_vector[i] > 0 and question_vector[i] > best_score:
            best_score = question_vector[i]
            best_word = vocabulary[i]
    return best_word

#now we need to answer to the question by looking at a sentence of the right speech.
#so firstly we need the original version of the speech
def speech_file_for(cleaned_name):
    """Return the path of the original speech (with its full stops) for a file name of cleaned/."""
    return os.path.join(SPEECHES_DIR, cleaned_name)

def generate_answer(word, speech_path):
    """Return the first sentence of the original speech that contains the key word."""
    with open(speech_path, "r", encoding="utf-8") as f:
        txt = f.read()
    for sentence in txt.split("."):  #each sentence is split by a full stop
        if word in tokenize_question(sentence):
            return " ".join(sentence.split()) + "."
    return "I don't know"


if __name__ == "__main__":
    # ---- refine_answer (Nancy) ----
    print(refine_answer("Comment protéger le climat ?", "Et je songe bien sûr à François Hollande"))
    print(refine_answer("Peux tu me parler du climat ?", "Et je songe bien sûr à François Hollande"))

    # ---- worked example: the 3 tiny texts of tests/ (Audrey) ----
    from tests.worked_example import (QUESTION, VOCABULARY, IDF_SCORES, DOC_MATRIX, FILES_NAMES,
                                      EXPECTED_TOKENS, EXPECTED_WORDS_IN_CORPUS,
                                      EXPECTED_QUESTION_VECTOR, EXPECTED_SIMILARITIES,
                                      EXPECTED_BEST_FILE, EXPECTED_KEY_WORD, EXPECTED_SENTENCE)
    tokens = tokenize_question(QUESTION)
    vector = question_tfidf_vector(tokens, VOCABULARY, IDF_SCORES)
    similarities = [round(cosine_similarity(row, vector), 3) for row in DOC_MATRIX]
    best_file = most_relevant_document(DOC_MATRIX, vector, FILES_NAMES)
    best_row = DOC_MATRIX[FILES_NAMES.index(best_file)]
    key_word = question_key_word(vector, best_row, VOCABULARY)
    sentence = generate_answer(key_word, os.path.join("tests", best_file))

    print("tokens       ", tokens == EXPECTED_TOKENS)                                      # True
    print("in corpus    ", words_in_corpus(tokens, VOCABULARY) == EXPECTED_WORDS_IN_CORPUS)  # True
    print("vector       ", [round(x, 3) for x in vector] == EXPECTED_QUESTION_VECTOR)      # True
    print("similarities ", similarities == EXPECTED_SIMILARITIES)                           # True
    print("best file    ", best_file == EXPECTED_BEST_FILE)                                 # True
    print("key word     ", key_word == EXPECTED_KEY_WORD)                                   # True
    print("sentence     ", sentence == EXPECTED_SENTENCE)                                   # True
