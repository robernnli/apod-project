# this file is in charge of creating the class Joke for objects
# return the information in an organized way

class Joke:
    def __init__(self, text):
        self.text = text

    def summary(self):
        return self.text

    @classmethod # make the method global, so that every object from the class can have access
    def from_json(cls, data):
        # TODO: get the joke text from the dictionary
        # Hint: look at what data["joke"] contains
        joke_text = data['joke']
        return cls(text=joke_text)

    # step 3
    def equals(self, other):
        return self.text == other.text