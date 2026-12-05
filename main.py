# main.py
# Owner: Audrey (issue #6) - checked by Nancy
# Shared names: prepare_corpus, part1_menu, answer_question, chatbot_mode, main
# Run from the repo root: python main.py

#we import all the functions we made so far
from cleaning import (SPEECHES_DIR, CLEANED_DIR, display_presidents,
                      lowercase_files, clean_punctuation_files)
from tfidf import tfidf_matrix, compute_idf, transpose
from features import (least_important_words, highest_tfidf_words,
                      chirac_top_words, nation_mentions, climate_ecology)
from chatbot import (tokenize_question, words_in_corpus, question_tfidf_vector,
                     most_relevant_document, question_key_word, speech_file_for, generate_answer, refine_answer)


def prepare_corpus():
    """Clean the speeches and build everything the menus need (done once, at startup)."""
    print("Preparing the speeches, please wait...")
    lowercase_files(SPEECHES_DIR, CLEANED_DIR)  # cleaned/ in lowercase
    clean_punctuation_files(CLEANED_DIR)  # punctuation removed
    matrix, vocabulary, files_names = tfidf_matrix(CLEANED_DIR)
    idf_scores = compute_idf(CLEANED_DIR)  # IDF of each word
    doc_matrix = transpose(matrix)  # one row per speech, for the chatbot
    print("Ready!\n")
    return matrix, vocabulary, files_names, idf_scores, doc_matrix

#----Styling for the display tools of the menu
LINE = "=" * 50

def print_banner(title):
    """Print a title between two lines of '='."""
    print("\n" + LINE)
    print(title)
    print(LINE)


def print_title(title):
    """Print the title of an answer."""
    print("\n↪ ▶ " + title + " ◀\n")


def pause():
    """Short break so the answer stays on screen before the menu comes back."""
    input("\n[Enter = back to the menu] ")


def join_names(items):
    """Turn a list into readable text: 'A', 'A and B', 'A, B and C'."""
    if len(items) == 0:
        return "nobody"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def print_wrapped(text, width=70):
    """Print a long text on several lines of at most 'width' characters."""
    line = ""
    for word in text.split():
        if len(line) + len(word) + 1 > width:  # the word doesn't fit: print the line, start a new one
            print(line)
            line = word
        elif line == "":
            line = word
        else:
            line = line + " " + word
    if line != "":
        print(line)   # the last line

#-----End of the styling tools

#---Now the real menu
def part1_menu(matrix, vocabulary, files_names):
    """Menu giving access to the presidents and the 5 features of Part I."""
    while True:
        print_banner("PART I: FEATURES")
        print("1. Presidents of the corpus")
        print("2. Least important words")
        print("3. Word(s) with the highest TF-IDF")
        print("4. Words most used by Chirac")
        print("5. Who talked about the nation")
        print("6. Who talked about climate, ecology, or both")
        print("0. Quit")
        choice = input("\nYour choice: ").strip()

        if choice == "":
            continue

        if choice == "1":
            print_title("Presidents of the corpus")
            print("The speeches of the corpus were given by:")
            display_presidents(files_names)

        elif choice == "2":
            words = least_important_words(matrix, vocabulary)
            print_title("Least important words")
            print_wrapped(str(len(words)) + " words are used by every president, so they tell no speech apart: "
                          + ", ".join(words) + ".")

        elif choice == "3":
            words = highest_tfidf_words(matrix, vocabulary)
            print_title("Word(s) with the highest TF-IDF")
            if len(words) == 1:
                print_wrapped('The most characteristic word of the corpus is "' + words[0] + '".')
            else:
                print_wrapped("The most characteristic words of the corpus are: " + join_names(words) + ".")

        elif choice == "4":
            words = chirac_top_words(CLEANED_DIR)
            print_title("Words most used by Chirac")
            if len(words) == 1:
                print_wrapped('Leaving aside the common words, Chirac\'s most used word is "' + words[0] + '".')
            else:
                print_wrapped("Leaving aside the common words, Chirac's most used words are: "
                              + join_names(words) + ".")

        elif choice == "5":
            presidents, top = nation_mentions(CLEANED_DIR)
            print_title("Who talked about the nation")
            print_wrapped(join_names(presidents) + " talked about the nation, and "
                          + top + " used the word most.")

        elif choice == "6":
            topics = climate_ecology(CLEANED_DIR)
            climate = [p for p, t in topics.items() if t == "climate"]
            ecology = [p for p, t in topics.items() if t == "ecology"]
            both = [p for p, t in topics.items() if t == "both"]
            print_title("Who talked about climate, ecology, or both")
            print("Climate: " + join_names(climate) + ".")
            print("Ecology: " + join_names(ecology) + ".")
            print("Both: " + join_names(both) + ".")

        elif choice == "0":
            print("Goodbye!~ :)")
            break

        else:
            print("Unknown choice, please type a number from 0 to 6.")
            continue

        pause()

#what the Bot will answer, according to the question. we just reuse our previous functions of "chatbot.py"
def answer_question(question, vocabulary, files_names, idf_scores, doc_matrix):
    """Return the chatbot's polished answer to one question."""
    tokens = tokenize_question(question)                                   # 1. clean the question
    if len(words_in_corpus(tokens, vocabulary)) == 0:                      # 2. no known word
        return refine_answer(question, "I don't know")

    question_vector = question_tfidf_vector(tokens, vocabulary, idf_scores)   # 3. vector
    best_file = most_relevant_document(doc_matrix, question_vector, files_names)  # 4. closest speech
    best_row = doc_matrix[files_names.index(best_file)]
    key_word = question_key_word(question_vector, best_row, vocabulary)    # 5. the beacon
    if key_word == "":
        return refine_answer(question, "I don't know")

    answer = generate_answer(key_word, speech_file_for(best_file))         # 6. the sentence
    if answer == "I don't know":                                          # no sentence found
        return refine_answer(question, "I don't know")
    return refine_answer(question, answer)                                 # 7. polish it

#the part of the menu giving access to the chatbot
def chatbot_mode(vocabulary, files_names, idf_scores, doc_matrix):
    """Conversation loop: answer the user's questions until they type 'quit'."""
    print_banner("CHATBOT MODE")
    print_wrapped("Ask me a question about the presidents' speeches, in French. "
                  "Type 'quit' to go back to the menu.")
    while True:
        question = input("\nYou: ").strip()
        if question == "":                         # Enter with nothing typed: ask again
            continue
        if question.lower() == "quit":
            break
        print()
        print_wrapped("Bot: " + answer_question(question, vocabulary, files_names, idf_scores, doc_matrix))


#The front door of the program: prepares the speeches once, then the main menu
def main():
    """Main program: prepare the corpus, then the 2-option menu (Part I features / chatbot)."""
    matrix, vocabulary, files_names, idf_scores, doc_matrix = prepare_corpus()
    while True:
        print_banner("MY FIRST CHATBOT")
        print("1. Part I features")
        print("2. Chatbot mode (ask a question)")
        print("0. Quit")
        choice = input("\nYour choice: ").strip()

        if choice == "":
            continue
        if choice == "1":
            part1_menu(matrix, vocabulary, files_names)
        elif choice == "2":
            chatbot_mode(vocabulary, files_names, idf_scores, doc_matrix)
        elif choice == "0":
            print("\nGoodbye!~ :)")
            break
        else:
            print("Unknown choice, please type 0, 1 or 2.")


if __name__ == "__main__":
    main()