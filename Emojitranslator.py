#Emoji transaltor
def transaltor(word):
    emojis={"happy":"😊",
    "sad":"😭",
    "breakup":"😒",
    "love":"❤️",
    "cool":"😎"}
    print(emojis.get(word.lower(),"emoji not found"))
transaltor("breakup")