# chatbot.py
# Owners: Audrey = question side (issues #4 and #5) / Nancy = polished answer (issue #3)
# Audrey: tokenize_question, words_in_corpus, question_tfidf_vector, dot_product,
#   vector_norm, cosine_similarity, most_relevant_document, speech_file_for, generate_answer
# Nancy: QUESTION_STARTERS, refine_answer
# Until Nancy's matrix is merged, use the values of tests/worked_example.py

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


#take 2 list of numbers (the speech and the question one) and say how much they "agree" by giving the total of the nonnull number at the end
def dot_product(list_a, list_b):
    """Return the dot product of two vectors of the same length."""
    total = 0
    for i in range(len(list_a)):        # i = 0, 1, 2, ... one position at a time
        total += list_a[i] * list_b[i]       # multiply the two numbers at this position, add to the total
    return total


#we normalize all if the number in the list of number to keep each number at a same proportion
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
def most_relevant_document(doc_matrix,question_vector, files_names):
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

def generate_answer(word,speech_path):

    with open(speech_path, "r", encoding="utf-8") as f:
        txt = f.read()
    for sentence in txt.split(".") : #each sentence is split by a full stop
        if word in tokenize_question(sentence):
            return " ".join(sentence.split()) + "."
    return "I don't know"




#if __name__ == "__main__":
#if __name__ == "__main__":
    # ---- refine_answer (Nancy) ----
   # print(refine_answer("Comment protéger le climat ?", "Et je songe bien sûr à François Hollande"))
   # print(refine_answer("Peux tu me parler du climat ?", "Et je songe bien sûr à François Hollande"))
    # ===================== 1. WORKED EXAMPLE (3 tiny texts) =====================
    # from tests.worked_example import (QUESTION, VOCABULARY, IDF_SCORES, DOC_MATRIX, FILES_NAMES,
    #                                   EXPECTED_TOKENS, EXPECTED_WORDS_IN_CORPUS,
    #                                   EXPECTED_QUESTION_VECTOR, EXPECTED_SIMILARITIES,
    #                                   EXPECTED_BEST_FILE, EXPECTED_KEY_WORD)
    # print("===== WORKED EXAMPLE =====")
    # tokens = tokenize_question(QUESTION)
    # print("tokens        ", tokens == EXPECTED_TOKENS)                                   # True
    # print("in corpus     ", words_in_corpus(tokens, VOCABULARY) == EXPECTED_WORDS_IN_CORPUS)  # True
    #
    # vector = question_tfidf_vector(tokens, VOCABULARY, IDF_SCORES)
    # print("vector        ", [round(x, 3) for x in vector] == EXPECTED_QUESTION_VECTOR)  # True
    # print("dot D3        ", round(dot_product(vector, DOC_MATRIX[2]), 3))               # 0.29
    # print("norm question ", round(vector_norm(vector), 3))                              # 0.538
    #
    # similarities = [round(cosine_similarity(row, vector), 3) for row in DOC_MATRIX]
    # print("similarities  ", similarities == EXPECTED_SIMILARITIES)                      # True
    # print("cosine zeros  ", cosine_similarity([0, 0, 0], [1, 2, 3]))                    # 0
    #
    # best_file = most_relevant_document(DOC_MATRIX, vector, FILES_NAMES)
    # print("best file     ", best_file == EXPECTED_BEST_FILE)                            # True
    # best_row = DOC_MATRIX[FILES_NAMES.index(best_file)]
    # print("key word      ", question_key_word(vector, best_row, VOCABULARY) == EXPECTED_KEY_WORD)  # True

    # ===================== 2. REAL SPEECHES (Nancy's functions) =====================
    # from cleaning import SPEECHES_DIR, CLEANED_DIR, lowercase_files, clean_punctuation_files
    # from tfidf import tfidf_matrix, compute_idf, transpose
    # print("\n===== REAL SPEECHES =====")
    # lowercase_files(SPEECHES_DIR, CLEANED_DIR)
    # clean_punctuation_files(CLEANED_DIR)
    # matrix, vocabulary, files_names = tfidf_matrix(CLEANED_DIR)
    # idf_scores = compute_idf(CLEANED_DIR)
    # doc_matrix = transpose(matrix)
    # print("vocabulary size", len(vocabulary))                                           # 1665
    #
    # question = "Comment une nation peut-elle prendre soin du climat ?"
    # tokens = tokenize_question(question)
    # print("in corpus     ", words_in_corpus(tokens, vocabulary))
    # # ['comment', 'une', 'nation', 'peut', 'elle', 'prendre', 'du', 'climat']
    #
    # real_vector = question_tfidf_vector(tokens, vocabulary, idf_scores)
    # for name, row in zip(files_names, doc_matrix):
    #     print("   ", name, round(cosine_similarity(row, real_vector), 3))
    # # Chirac1 0.008, Chirac2 0.01, Giscard dEstaing 0.0, Hollande 0.008,
    # # Macron 0.059, Mitterrand1 0.007, Mitterrand2 0.023, Sarkozy 0.044
    #
    # best_file = most_relevant_document(doc_matrix, real_vector, files_names)
    # print("best file     ", best_file)                                                  # Nomination_Macron.txt
    # best_row = doc_matrix[files_names.index(best_file)]
    # print("key word      ", question_key_word(real_vector, best_row, vocabulary))       # climat
    #
    # key = question_key_word(real_vector, best_row, vocabulary)
    # print("speech path   ", speech_file_for(best_file))      # ./speeches/Nomination_Macron.txt
    # print("answer        ", generate_answer(key, speech_file_for(best_file)))
    # # Et je songe bien sûr à François Hollande, faisant oeuvre de précurseur avec l'Accord de Paris
    # # sur le climat et protégeant les Français dans un monde frappé par le terrorisme.
