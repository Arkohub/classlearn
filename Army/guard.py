class Guard():
    def __init__(self, name, weapon, locx, locy, mood):
        self.name = name
        self.weapon = weapon
        self.locx = locx
        self.locy = locy
        self.mood = mood
    ''' This is the method we are using to switch weapons on our guards.'''
    def switchweapon(self, weapon):
        self.weapon = weapon
        return