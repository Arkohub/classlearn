class Retriever():
    def __init__(self, name, test, originalq, varq, gender, purpose):
        self.name = name
        self.test = test
        self.originalq = originalq
        self.varq = varq
        self.gender = gender
        self.purpose = purpose
        purpose = "to pass butter."
# Now to define some methods to inform the bot that it can swap things in and out.
    # def Purposefind(self, purpose):
    #     self.purpose = "'To pass Butter'"
    #     return
    def Namechange(self, name):
        self.name = name
        return
    def Genderswap(self, gender):
        self.gender = gender
        print ("gender is a construct, nothing is real")
        return
    