import Bots #import from the place where classes are.
# could also be more specific such as:
from Bots import Retriever
import csv #I assume I have to put this here in order to read a CSV but I haven't put it anywhere so I assume it's built into python.


bot1 = Retriever("Bill", "test", "OriginalQ", "VarQ", "Gender", "Purpose") # create an instance of the retriever. in this case called bot1.
print (f" Hello {bot1.name}. It is good to see you. Here is some information about yourself.")
print (f"You will be running this test: {bot1.test}")
print (f"Your gender is: {bot1.gender}")
print (f"your purpose is: {bot1.purpose}")


print (f"{bot1.name}, you have asked for a new life. You have been assigned the following:")
print (f"Your Gender is: {bot1.gender}")
print (f"Your purpose is: {bot1.purpose}")


print ("Now I'm going to use the name method to give you a new name.")


# I need to open the CSV file somewhere
with open("namelist.csv") as listofnames: #name of the csv file that we'll be reading from.
    reader = csv.DictReader(listofnames) #reader is an arbitrary name. Just calling it 'reader'. Same with 'listofnames' it can be anything.
    for row in reader:
        name = row["Name"]
        bot1.Namechange(name)
        print (f"Your name is now: {name}")


bot1.Namechange("Billy") #This will also work to enact the method.
