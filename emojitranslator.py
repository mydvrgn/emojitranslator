def main():
    print("Let's build your emoji dictionary! Press enter when you are done.")
    emoji_dict = build_emoji_dict()
    print_emoji_dict(emoji_dict)
    sentence = input("Enter a sentence: ")
    translate(sentence, emoji_dict)
    while sentence != "":
        sentence = input("Enter a sentence: ")
        translate(sentence, emoji_dict)
def build_emoji_dict():    
    word = input("Word: ")
    dictionary = {}
    if word != "":
        emoji = input(f"Emoji for {word.lower()}: ")
        dictionary[word.lower()] = emoji
    while word != "":
        word = input("Word: ")
        if word != "":
            emoji = input(f"Emoji for {word.lower()}: ")
            dictionary[word.lower()] = emoji
    print(f"Words in your dictionary: {len(dictionary)}")
    return dictionary

def print_emoji_dict(emoji_dict):
    for word in emoji_dict:
        print(f"{word}: {emoji_dict[word]}")

def translate(sentence, emoji_dict):
    translatesentence = sentence.split()
    finalsentence = ""
    for word in translatesentence:
        if word.lower() in emoji_dict:
            finalsentence += emoji_dict[word.lower()] + " "
        else:
            finalsentence += word + " "
    print(finalsentence)        
if __name__ == "__main__":
    main()
