import pickle

class OnFirstStartup():
    def __init__(self):
        # class where on startup all the levels are put where they should be etc...
        # use pickle to save the data.
        self.main_xp = 0
        self.studying_xp = 0
        self.dedication_xp = 0
        self.productivity_xp = 0

        self.main_level = 0
        self.studying_level = 0
        self.dedication_level = 0
        self.productivity_level = 0

        pickle.dump(self.main_xp, open("sources/data/main_xp.dat", "wb"))
        pickle.dump(self.studying_xp, open("sources/data/studying_xp.dat", "wb"))
        pickle.dump(self.dedication_xp, open("sources/data/dedication_xp.dat", "wb"))
        pickle.dump(self.productivity_xp, open("sources/data/productivity_xp.dat", "wb"))

        pickle.dump(self.main_level, open("sources/data/main_level.dat", "wb"))
        pickle.dump(self.studying_level, open("sources/data/studying_level.dat", "wb"))
        pickle.dump(self.dedication_level, open("sources/data/dedication_level.dat", "wb"))
        pickle.dump(self.productivity_level, open("sources/data/productivity_level.dat", "wb"))
