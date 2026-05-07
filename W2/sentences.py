import random

def get_determiner(quantity):

    if quantity == 1:
        determiners = ["a", "one", "the"]
    else:
        determiners = ["some", "many", "the"]

    chosen_determiner = random.choice(determiners)
    return chosen_determiner

def get_noun(quantity):
    
    if quantity == 1:
        nouns = ["bird", "boy", "car", "cat", "child", "dog", "girl", "man", "rabbit", "woman"]
    else:
        nouns = ["birds", "boys", "cars", "cats", "children", "dogs", "girls", "men", "rabbits", "women"]

    chosen_noun = random.choice(nouns)
    return chosen_noun

def get_verb(quantity, tense):

    past_verbs = ["talked", "drank", "ate", "grew", "laughed", "thought", "ran", "slept", "talked", "walked", "wrote"]
    present_singular_verbs = ["talks", "drinks", "eats", "grows", "laughs", "thinks", "runs", "sleeps", "talks", "walks", "writes"]
    present_plural_verbs = ["talk", "drink", "eat", "grow", "laugh", "think", "run", "sleep", "talk", "walk", "write"]
    future_verbs = ["will talk", "will drink", "will eat", "will grow", "will laugh", "will think", "will run", "will sleep", "will talk", "will walk", "will write"]

    if tense == "past":
        verbs = past_verbs
    elif tense == "present" and quantity == 1:
        verbs = present_singular_verbs
    elif tense == "present" and quantity != 1:
        verbs = present_plural_verbs
    elif tense == "future":
        verbs = future_verbs

    chosen_verb = random.choice(verbs)
    return chosen_verb

def get_preposition():
    
    prepositions = ["about", "above", "across", "after", "along", "around", "at", "before", "behind", "below", "beyond", "by", "despite", "except", "for", "from", "in", "into", "near", "of", "off", "on", "onto", "out", "over", "past", "to", "under", "with", "without"]

    chosen_preposition = random.choice(prepositions)
    return chosen_preposition

def get_prepositional_phrase(quantity):
    
    preposition = get_preposition()
    determiner = get_determiner(quantity)
    noun = get_noun(quantity)

    prepositional_phrase = f"{preposition} {determiner} {noun}"
    return prepositional_phrase

def make_sentence(quantity, tense):
    
    determiner = get_determiner(quantity)
    noun = get_noun(quantity)
    verb = get_verb(quantity, tense)
    prepositional_phrase = get_prepositional_phrase(quantity)

    sentence = f"{determiner} {noun} {verb} {prepositional_phrase}."
    return sentence.capitalize()

def main():

    sentences = [
        make_sentence(1, "past"),
        make_sentence(1, "present"),
        make_sentence(1, "future"),
        make_sentence(2, "past"),
        make_sentence(2, "present"),
        make_sentence(2, "future"),
    ]

    for sentence in sentences:
        print(sentence)


if __name__ == "__main__":
    main()
