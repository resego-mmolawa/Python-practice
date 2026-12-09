def add_prefix_un(word):
    newWord = "un" + word
    return newWord

# print (add_prefix_un("happy"))


def make_word_groups(vocab_words):
    first = vocab_words[0]
    separator = " :: " + first
    words = separator.join(vocab_words)
    return words

# print(make_word_groups(["re", "close", "joy", "lighten", "balm", "trust", "crust"]))


def remove_suffix_ness(word):

    rootWord = word.removesuffix("ness")
    if rootWord[-1] == "i":
        rootWord1 = rootWord.removesuffix("i")
        finalWord = rootWord1 + "y"
    else:
        return rootWord

    return finalWord
        
print(remove_suffix_ness("strangeness"))


def adjective_to_verb(sentence, index):

    word = sentence.split()[index].rstrip(".")
    wordWithSuffix = word + "en"\

    return wordWithSuffix
    # return word

print(adjective_to_verb('I need to make that bright', -1))
