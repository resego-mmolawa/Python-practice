def capitalize_title(title):
    capitalized = title.title()

    return capitalized

# print(capitalize_title("my hobbies"))


def check_sentence_ending(sentence):
    if sentence.endswith("."):
        return True
    return False

# print(check_sentence_ending("Naruto can definetly beat Luffy in a battle."))


def clean_up_spacing(sentence):
    sentence = sentence.lstrip()
    sentence = sentence.rstrip()

    return sentence

print(repr(clean_up_spacing("        I like to go on hikes with my dog.     ")))


def replace_word_choice(sentence, old_word, new_word):
    return sentence.replace(old_word, new_word)

print(replace_word_choice("I bake good cakes", "good", "insane"))
