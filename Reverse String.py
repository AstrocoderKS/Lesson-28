class Reverser:
    def __init__(self, text):
        self.__text = text

    def Reversed_Words(self):
        words = self.__text.split()
        self.Reversed_Words.__split[::-1]
        return " ".join()

text = input("Please enter your word to be reversed here.")
reversed_text = text[::-1]

print(reversed_text)