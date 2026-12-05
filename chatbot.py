# chatbot.py
# Owners: Audrey = question side (issues #4 and #5) / Nancy = polished answer (issue #3)
# Audrey: tokenize_question, words_in_corpus, question_tfidf_vector, dot_product,
#   vector_norm, cosine_similarity, most_relevant_document, speech_file_for, generate_answer
# Nancy: QUESTION_STARTERS, refine_answer
# Until Nancy's matrix is merged, use the values of tests/worked_example.py

# Dictionnaire des formules d'introduction selon le début de la question
QUESTION_STARTERS = {
    "comment": "Après analyse du texte, ",
    "pourquoi": "Parce que, ",
    "peux tu": "Oui, bien sûr ! ",
    "pouvez vous": "Oui, bien sûr ! ",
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


print(refine_answer("Comment protéger le climat ?", "Et je songe bien sûr à François Hollande"))
print(refine_answer("Peux tu me parler du climat ?", "Et je songe bien sûr à François Hollande"))