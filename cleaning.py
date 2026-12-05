# cleaning.py
# Owner: Nancy (issue #1) - checked by Audrey
# Shared names: SPEECHES_DIR, CLEANED_DIR, list_of_files, extract_president_name,
#   PRESIDENT_FIRST_NAMES, president_names, display_presidents,
#   lowercase_files, remove_punctuation, clean_punctuation_files
# Always open files with encoding="utf-8". Always return files_names sorted.

import os

# Chemins vers les dossiers de discours et de fichiers nettoyés
SPEECHES_DIR = "./speeches"
CLEANED_DIR = "./cleaned"


#Lister tous les fichiers d'un dossier qui ont une extension donnée
def list_of_files(directory, extension):
    """Return sorted list of files ending with the given extension."""
    files_names = []
    for filename in os.listdir(directory):
        if filename.endswith(extension):
            files_names.append(filename)
    return sorted(files_names)

#Affiche les 8 fichiers de discours triés par ordre alphabétique
'''print(list_of_files(SPEECHES_DIR, "txt"))'''


#Extraire le nom du président à partir du nom de fichier
def extract_president_name(filename):
    """Return the president's last name from a speech filename."""
    name = filename.replace("Nomination_", "").replace(".txt", "")
    if name[-1].isdigit():
        name = name[:-1]
    return name

# Test : affiche le nom du président pour deux fichiers de discours
'''print(extract_president_name("Nomination_Chirac1.txt"))
print(extract_president_name("Nomination_Giscard dEstaing.txt"))'''


# Dictionnaire associant chaque nom de président à son prénom
PRESIDENT_FIRST_NAMES = {
    "Chirac": "Jacques",
    "Giscard dEstaing": "Valéry",
    "Hollande": "François",
    "Macron": "Emmanuel",
    "Mitterrand": "François",
    "Sarkozy": "Nicolas"
}


# Obtenir la liste des présidents sans doublons
def president_names(files_names):
    """Return list of president names without duplicates."""
    names = []
    for filename in files_names:
        name = extract_president_name(filename)
        if name not in names:
            names.append(name)
    return names


# Afficher chaque président avec son prénom
def display_presidents(files_names):
    """Print each president's full name (first name + last name)."""
    names = president_names(files_names)
    for name in names:
        first_name = PRESIDENT_FIRST_NAMES.get(name, "")
        print(first_name, name)

# Test : affiche les 6 présidents avec prénoms, sans doublons
'''files = list_of_files(SPEECHES_DIR, "txt")
display_presidents(files)'''


#copier les discours dans cleaned/ en les passant en minuscules
def lowercase_files(speeches_dir, cleaned_dir):
    """Copy all speech files to cleaned_dir in lowercase."""
    if not os.path.exists(cleaned_dir):
        os.mkdir(cleaned_dir)
    for filename in list_of_files(speeches_dir, "txt"):
        with open(os.path.join(speeches_dir, filename), "r", encoding="utf-8") as f:
            text = f.read()
        with open(os.path.join(cleaned_dir, filename), "w", encoding="utf-8") as f:
            f.write(text.lower())


#supprimer la ponctuation d'un texte en gardant les lettres et espaces
def remove_punctuation(text):
    """Remove punctuation, replace apostrophes and hyphens with spaces."""
    text = text.replace("'", " ")
    text = text.replace("’", " ")
    text = text.replace("-", " ")
    result = ""
    for char in text:
        if char.isalpha() or char == " " or char == "\n":
            result += char
    return result


#appliquer la suppression de ponctuation sur tous les fichiers de cleaned/
def clean_punctuation_files(cleaned_dir):
    """Remove punctuation from all files in cleaned_dir."""
    for filename in list_of_files(cleaned_dir, "txt"):
        filepath = os.path.join(cleaned_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(remove_punctuation(text))

# crée le dossier cleaned/ avec les fichiers nettoyés
'''lowercase_files(SPEECHES_DIR, CLEANED_DIR)
clean_punctuation_files(CLEANED_DIR)
print("cleaned/ créé avec succès")'''

# affiche les 200 premiers caractères du discours de Macron nettoyé
'''with open("./cleaned/Nomination_Macron.txt", "r", encoding="utf-8") as f:
    print(f.read()[:200])'''