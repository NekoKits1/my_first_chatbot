# features.py
# Owners: Audrey = features 1, 2 (issue #5) / Nancy = features 3, 4, 5 (issue #3)
# Shared names: least_important_words, highest_tfidf_words (Audrey),
#   STOP_WORDS (French), chirac_top_words, nation_mentions, climate_ecology (Nancy)
# Test: python features.py (prints features 1, 2 and 5 on the real speeches; needs cleaned/)

import os
from cleaning import list_of_files, extract_president_name
from tfidf import count_words

# Liste de mots français très courants qui n'apportent pas de sens
STOP_WORDS = [
    "le", "la", "les", "l", "de", "des", "du", "d", "un", "une",
    "et", "est", "en", "que", "qui", "dans", "ce", "il", "ne",
    "sur", "se", "pas", "plus", "son", "sa", "ses", "au", "aux",
    "nous", "je", "par", "pour", "avec", "tout", "mais", "ou",
    "cette", "a", "être", "avoir", "aussi", "leur", "bien",
    "elle", "si", "entre", "y", "à", "nos", "mes", "mon", "ma",
    "ces", "ont", "été", "c", "n", "s", "qu", "j"
]

# Trouver les mots les plus utilisés par Chirac, en excluant les stop words
def chirac_top_words(cleaned_dir):
    """Return the most frequent words used by Chirac, excluding stop words."""
    # Compter tous les mots de tous les discours de Chirac
    total_counts = {}
    for filename in list_of_files(cleaned_dir, "txt"):
        if extract_president_name(filename) == "Chirac":
            with open(os.path.join(cleaned_dir, filename), "r", encoding="utf-8") as f:
                text = f.read()
            counts = count_words(text)
            for word, count in counts.items():
                if word not in STOP_WORDS:
                    if word in total_counts:
                        total_counts[word] += count
                    else:
                        total_counts[word] = count
    # Trouver le score maximum et retourner tous les mots qui l'atteignent
    max_count = max(total_counts.values())
    return [word for word, count in total_counts.items() if count == max_count]

# Test : mots les plus fréquents chez Chirac (sans stop words)
'''from cleaning import lowercase_files, clean_punctuation_files
lowercase_files("./speeches", "./cleaned")
clean_punctuation_files("./cleaned")
print(chirac_top_words("./cleaned"))'''

# Trouver quels présidents mentionnent "nation" et lequel l'utilise le plus
def nation_mentions(cleaned_dir):
    """Return list of presidents who said 'nation' and the one who said it most."""
    president_count = {}
    for filename in list_of_files(cleaned_dir, "txt"):
        name = extract_president_name(filename)
        with open(os.path.join(cleaned_dir, filename), "r", encoding="utf-8") as f:
            text = f.read()
        counts = count_words(text)
        if "nation" in counts:
            if name in president_count:
                president_count[name] += counts["nation"]
            else:
                president_count[name] = counts["nation"]
    # Liste des présidents qui ont dit "nation"
    presidents = list(president_count.keys())
    # Celui qui l'a dit le plus
    top = max(president_count, key=president_count.get)
    return presidents, top

# Test : quels présidents disent "nation" et lequel le plus
'''presidents, top = nation_mentions("./cleaned")
print("Ont mentionné nation :", presidents)
print("Le plus souvent :", top)'''

# Identifier quels présidents parlent de climat, d'écologie ou des deux
def climate_ecology(cleaned_dir):
    """Return dict {president: 'climate', 'ecology', 'both'} for those who mention them."""
    result = {}
    for filename in list_of_files(cleaned_dir, "txt"):
        name = extract_president_name(filename)
        with open(os.path.join(cleaned_dir, filename), "r", encoding="utf-8") as f:
            text = f.read()
        words = text.split()
        has_climate = "climat" in words
        has_ecology = "ecologie" in words or "écologie" in words or "écologique" in words or "ecologique" in words
        if has_climate and has_ecology:
            result[name] = "both"
        elif has_climate:
            result[name] = "climate"
        elif has_ecology:
            result[name] = "ecology"
    return result


#~~~Audrey's features 1,2
#identify the least important words of the corpus. [least important in the case where for all speeches, the TF-IDF = 0]
def least_important_words(matrix, vocabulary):
    """Return the words whose TF-IDF is 0 in every file (feature 1)."""
    words = []
    for i in range(len(vocabulary)):
        if all(score == 0 for score in matrix[i]):   # the whole row is 0 → word present in every speech
            words.append(vocabulary[i])
    return words

def highest_tfidf_words(matrix, vocabulary):
    """Return the word(s) with the highest TF-IDF score in the corpus (feature 2)."""
    highest = 0
    for row in matrix:  # 1st pass: the biggest number of the whole matrix
        if max(row) > highest:
            highest = max(row)
    words = []
    for i in range(len(vocabulary)):  # 2nd pass: every word that reaches it (ties included)
        if max(matrix[i]) == highest:
            words.append(vocabulary[i])
    return words

# Quels présidents parlent de climat, écologie ou les deux
if __name__ == "__main__":
    print(climate_ecology("./cleaned"))

    # Audrey's features 1, 2
    from cleaning import CLEANED_DIR
    from tfidf import tfidf_matrix

    matrix, vocabulary, files_names = tfidf_matrix(CLEANED_DIR)
    print("feature 1,  the least important words :", least_important_words(matrix, vocabulary))  # 32 words: a, aux, ce, dans, de, ...
    print("feature 2, the most important(s) word(s): ", highest_tfidf_words(matrix, vocabulary))  # ['doit']
