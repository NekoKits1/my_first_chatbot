# tfidf.py
# Owner: Nancy (issue #2) - checked by Audrey
# Shared names: count_words, compute_idf, transpose, tfidf_matrix
# tfidf_matrix returns: matrix (words x files), vocabulary (sorted), files_names (sorted)

import os
import math


# Compter le nombre d'occurrences de chaque mot dans un texte (TF)
def count_words(text):
    """Return a dict mapping each word to its count."""
    words = text.split()
    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return word_count

# Doit afficher {'the': 2, 'nation': 1, 'loves': 1, 'climate': 1}
'''print(count_words("the nation loves the climate"))'''


#Calculer le score IDF de chaque mot du corpus (mesure de rareté)
def compute_idf(directory):
    """Return a dict mapping each word to its IDF score."""
    files = sorted([f for f in os.listdir(directory) if f.endswith("txt")])
    total_docs = len(files)

    # Pour chaque mot, compter dans combien de documents il apparaît
    doc_count = {}
    for filename in files:
        with open(os.path.join(directory, filename), "r", encoding="utf-8") as f:
            text = f.read()
        # set() pour avoir les mots uniques de ce document
        unique_words = set(text.split())
        for word in unique_words:
            if word in doc_count:
                doc_count[word] += 1
            else:
                doc_count[word] = 1

    # Calculer l'IDF : log10(nombre total de docs / nombre de docs contenant le mot)
    idf_scores = {}
    for word, count in doc_count.items():
        idf_scores[word] = math.log10(total_docs / count)

    return idf_scores

# Test sur tests/ brut : problème car les fichiers ne sont pas nettoyés (majuscules, ponctuation)
'''idf = compute_idf("./tests")
for word, score in sorted(idf.items()):
    print(f"{word}: {round(score, 3)}")'''

# Test sur tests/ nettoyé : doit donner the→0.0, nation/climate/is→0.176, loves/strong/changing→0.477
'''from cleaning import lowercase_files, clean_punctuation_files
lowercase_files("./tests", "./tests_cleaned")
clean_punctuation_files("./tests_cleaned")
idf = compute_idf("./tests_cleaned")
for word, score in sorted(idf.items()):
    print(f"{word}: {round(score, 3)}")'''


# Transposer une matrice (lignes ↔ colonnes), nécessaire pour passer de mots×discours à discours×mots
def transpose(matrix):
    """Return the transposed matrix (rows become columns)."""
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        result.append(new_row)
    return result

# Test : [[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
'''m = [[1, 2, 3], [4, 5, 6]]
print(transpose(m))'''


# Rôle : construire la matrice TF-IDF complète (un score par mot et par discours)
def tfidf_matrix(directory):
    """Return the TF-IDF matrix (words x files), vocabulary, and files_names."""
    files = sorted([f for f in os.listdir(directory) if f.endswith("txt")])
    idf_scores = compute_idf(directory)

    # Vocabulaire trié : chaque mot unique du corpus, par ordre alphabétique
    vocabulary = sorted(idf_scores.keys())

    # Pour chaque fichier, compter les mots (TF)
    tf_per_file = []
    for filename in files:
        with open(os.path.join(directory, filename), "r", encoding="utf-8") as f:
            text = f.read()
        tf_per_file.append(count_words(text))

    # Construire la matrice : TF-IDF = TF × IDF pour chaque mot dans chaque fichier
    matrix = []
    for word in vocabulary:
        row = []
        for file_index in range(len(files)):
            tf = tf_per_file[file_index].get(word, 0)
            tfidf = tf * idf_scores[word]
            row.append(tfidf)
        matrix.append(row)

    return matrix, vocabulary, files

# Test : matrice sur les 3 mini-textes nettoyés, doit correspondre au tableau de l'exemple
'''from cleaning import lowercase_files, clean_punctuation_files
lowercase_files("./tests", "./tests_cleaned")
clean_punctuation_files("./tests_cleaned")
matrix, vocabulary, files = tfidf_matrix("./tests_cleaned")
print("Vocabulaire:", vocabulary)
for i, word in enumerate(vocabulary):
    scores = [round(s, 3) for s in matrix[i]]
    print(f"{word}: {scores}")'''