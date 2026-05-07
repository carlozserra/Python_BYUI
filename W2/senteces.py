import random

def get_determiner(quantity):

    if quantity == 1:
        words = ["a", "one", "the"]
    else:
        words = ["some", "many", "the"]

    word = random.choice(words)
    return word

def get_noun(quantity):

    if quantity == 1:
        words = ["bird", "boy", "car", "cat", "child", "dog", "girl", "man", "rabbit", "woman"]
    else:
        words = ["birds", "boys", "cars", "cats", "children", "dogs", "girls", "men", "rabbits", "women"]

    word = random.choice(words)
    return word

def get_verb(quantity, tense):
    """Return a randomly chosen verb."""
    past_verbs = ["drank", "ate", "grew", "laughed", "thought", "ran", "slept", "talked", "walked", "wrote"]
    present_singular_verbs = ["drinks", "eats", "grows", "laughs", "thinks", "runs", "sleeps", "talks", "walks", "writes"]
    present_plural_verbs = ["drink", "eat", "grow", "laugh", "think", "run", "sleep", "talk", "walk", "write"]
    future_verbs = ["will drink", "will eat", "will grow", "will laugh", "will think", "will run", "will sleep", "will talk", "will walk", "will write"]

    if tense == "past":
        words = past_verbs
    elif tense == "present" and quantity == 1:
        words = present_singular_verbs
    elif tense == "present" and quantity != 1:
        words = present_plural_verbs
    elif tense == "future":
        words = future_verbs

    word = random.choice(words)
    return word

def make_sentence(quantity, tense):
    """Build and return a sentence with three words."""
    determiner = get_determiner(quantity)
    noun = get_noun(quantity)
    verb = get_verb(quantity, tense)

    sentence = f"{determiner} {noun} {verb}."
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
