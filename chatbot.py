# chatbot.py
# Owners: Audrey = question side (issues #4 and #5) / Nancy = polished answer (issue #3)
# Audrey: tokenize_question, words_in_corpus, question_tfidf_vector, dot_product,
#   vector_norm, cosine_similarity, most_relevant_document, speech_file_for, generate_answer
# Nancy: QUESTION_STARTERS, refine_answer
# Until Nancy's matrix is merged, use the values of tests/worked_example.py

import re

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

#
#def dot_product(a, b):





if __name__ == "__main__":
    from tests.worked_example import EXPECTED_TOKENS, QUESTION, VOCABULARY, EXPECTED_WORDS_IN_CORPUS, IDF_SCORES
    words = tokenize_question(QUESTION)
    print(words_in_corpus(words, VOCABULARY))
    vector = question_tfidf_vector(words, VOCABULARY, IDF_SCORES)
    #print([round(x, 3) for x in vector])
    print(vector)


