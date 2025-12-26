import pickle

class RoyalHero:
    def __init__(self, name, code):
        self.name = name
        self.code = code
        self.health = 100
        self.relics = []
        self.current_quest = None

    def save(self):
        with open(f"{self.name}_royal.pkl", "wb") as f:
            pickle.dump(self, f)

    @staticmethod
    def load(name):
        try:
            with open(f"{name}_royal.pkl", "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return None