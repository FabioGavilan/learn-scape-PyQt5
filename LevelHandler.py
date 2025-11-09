class LevelHandler():
    def __init__(self, level, xp):
        self.level = level
        self.xp = xp
        self.xp_cap = 100
        for i in range(1, self.level+1):
            self.xp_cap += 13*i
    
    def __xpCap(self, returnValue = False):
        self.xp_cap += self.level*13
        if returnValue:
            return self.xp_cap

    def levelUp(self, returnValue = False):
        while self.xp >= self.xp_cap:
            self.level += 1        
            self.xp -= self.xp_cap # vooraleer de nieuwe xp_cap wordt ingesteld
            self.__xpCap(returnValue)            
            
    def returnXpCounter(self):
        return f"{self.xp}/{self.xp_cap}"
            
    def returnLevel(self):
        return self.level    

    def returnXp(self):
        return self.xp