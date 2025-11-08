#from guard import Guard
import guard

g1 = guard.Guard("Jeff", "Sword", 3, 4, "Happy")
g2 = guard.Guard("Fraz", "Staff", 7, 9, "Contemplative")



print(g1.name)
print(g1.weapon)
print(g1.mood)

print(g2.name, g2.mood)

g1.switchweapon("gun")
print(g1.weapon)
