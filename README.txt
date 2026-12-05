==============================================================================
                               MY FIRST CHATBOT
==============================================================================

EFREI Paris - I2 NEW - Python for Databases - 2026-2027
Pair project by Nancy and Audrey Kitio
Teacher: Ibtihel Ben Ltaifa


------------------------------------------------------------------------------
1. ABOUT
------------------------------------------------------------------------------

This program is a small chatbot that answers questions about the inauguration
speeches of 6 French presidents (8 speeches in total).

It does not use artificial intelligence. It counts words:
  - it gives every word of every speech a score (TF-IDF) that says how
    typical the word is of that speech;
  - when you ask a question, it finds the speech that looks most like your
    question, and answers with a sentence taken from that speech.

The program also answers 5 questions about the speeches (Part I features).


------------------------------------------------------------------------------
2. REQUIREMENTS
------------------------------------------------------------------------------

  - Python 3.10 or later.
  - Nothing to install: the program only uses Python's standard modules
    (os, re, math).
  - The "speeches" folder must stay next to main.py.


------------------------------------------------------------------------------
3. LIST OF PROGRAMS
------------------------------------------------------------------------------

my_first_chatbot/
|
|-- main.py          The program to launch. Prepares the speeches once, then
|                    shows the menus (Part I features and chatbot mode).
|
|-- cleaning.py      Reads the speech files, finds the presidents' names and
|                    first names, and creates the "cleaned" folder (lowercase,
|                    no punctuation).
|
|-- tfidf.py         Counts the words (TF), computes how rare each word is
|                    (IDF), builds the TF-IDF matrix and turns it around
|                    (transpose).
|
|-- features.py      The 5 features of Part I (least important words, highest
|                    TF-IDF, Chirac's words, the nation, climate and ecology).
|
|-- chatbot.py       The chatbot: cleans the question, turns it into numbers,
|                    finds the closest speech, picks the key word, finds the
|                    answer sentence and polishes it.
|
|-- speeches/        The 8 original speeches given with the project.
|
|-- cleaned/         The same 8 speeches, in lowercase and without
|                    punctuation. Created again by main.py at each launch.
|
|-- tests/           3 tiny texts and their expected results, used to check
|                    our functions. Run "python chatbot.py" to see the check.
|
`-- README.txt       This file.


------------------------------------------------------------------------------
4. HOW TO RUN
------------------------------------------------------------------------------

Open a terminal in the my_first_chatbot folder and type:

    python main.py

The program first prepares the speeches (a few seconds):

    Preparing the speeches, please wait...
    Ready!

Then the main menu appears:

    1. Part I features
    2. Chatbot mode (ask a question)
    0. Quit

Type the number of your choice and press Enter. Type 0 to quit.


------------------------------------------------------------------------------
5. MENU GUIDE
------------------------------------------------------------------------------

5.1 Part I features (choice 1 of the main menu)

    1. Presidents of the corpus
       The 6 presidents, each once, with their first name.

    2. Least important words
       The words used by every president (their TF-IDF is 0 everywhere),
       for example "de", "et", "la", "france", "peuple".

    3. Word(s) with the highest TF-IDF
       The most characteristic word of the corpus: frequent in one speech,
       rare in the others. Result: "doit".

    4. Words most used by Chirac
       Chirac's favourite word, leaving aside the common words.
       Result: "france".

    5. Who talked about the nation
       The presidents who used the word "nation", and who used it most.
       Result: Chirac, Hollande, Macron and Mitterrand; Chirac used it most.

    6. Who talked about climate, ecology, or both
       Result: Macron talked about climate; Hollande and Sarkozy about
       ecology; nobody about both.

    0. Quit
       Says goodbye and goes back to the main menu.

After each answer, press Enter to come back to the menu.

5.2 Chatbot mode (choice 2 of the main menu)

    - Type your question in French and press Enter. The chatbot answers.
    - You can ask as many questions as you want.
    - Type quit to go back to the main menu.
    - If none of your words appear in the speeches, the chatbot answers:
      "Je ne sais pas répondre à cette question."


------------------------------------------------------------------------------
6. HOW THE CHATBOT FINDS ITS ANSWER
------------------------------------------------------------------------------

  1. The question is cleaned like the speeches: lowercase, no punctuation,
     then cut into words.
  2. It keeps only the words that also appear in the speeches.
  3. The question becomes a list of numbers (its TF-IDF vector): for each
     word, how often it is in the question times how rare it is in the
     speeches.
  4. The cosine similarity measures how close the question is to each
     speech (from 0 = nothing in common to 1 = same words). The speech with
     the highest score is chosen.
  5. The key word is the most important word of the question that is also
     present in the chosen speech.
  6. The answer is the first sentence of the original speech containing the
     key word (a sentence = the text between two full stops).
  7. The answer is polished: an opening chosen from the start of the
     question ("Comment" -> "Après analyse du texte, "), and a full stop.


------------------------------------------------------------------------------
7. EXAMPLE QUESTIONS
------------------------------------------------------------------------------

You: Comment une nation peut-elle prendre soin du climat ?
Bot: Après analyse du texte, et je songe bien sûr à François Hollande,
     faisant oeuvre de précurseur avec l'Accord de Paris sur le climat et
     protégeant les Français dans un monde frappé par le terrorisme.

You: Peux-tu me dire comment une nation peut-elle prendre soin du climat ?
Bot: Oui, bien sûr ! et je songe bien sûr à François Hollande, faisant
     oeuvre de précurseur avec l'Accord de Paris sur le climat et
     protégeant les Français dans un monde frappé par le terrorisme.

You: Pourquoi la France doit-elle rester unie ?
Bot: Parce que, la France doit mettre fin à des temps où les repères
     civiques se sont trouvés brouillés.

You: Bonjour toi
Bot: Je ne sais pas répondre à cette question.


------------------------------------------------------------------------------
8. LIMITS AND IMPROVEMENTS
------------------------------------------------------------------------------

Limits
  - The chatbot does not write its own sentences: it quotes the closest
    speech. It only counts words, it does not understand their meaning.
  - If two sentences contain the key word, it always takes the first one.
  - Questions must be in French, like the speeches.

Our improvements
  - Key word: the brief takes the question word with the highest TF-IDF.
    That word can be missing from the chosen speech (for example
    "comment"), so we choose it only among the words of that speech.
    We then get the answer of the brief's example.
  - The curly apostrophe (’) that phones often type is handled in
    questions.
  - The speeches are prepared only once, when the program starts, so each
    answer is instant.
  - Empty or unknown choices in the menus do not stop the program.

The bonus part (Part III) was not done.
