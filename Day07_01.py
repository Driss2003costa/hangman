
import random
from english_words import get_english_words_set

values = 0

liste = []
penality = 0

response = "costac"

def arbiter(value):
	if value >= 12:
		return "You loose" 


def randomchoice():
	numbers = {1, 2, 3, 4, 5, 6}
	lists = list(numbers)
	randoms = random.choice(lists)
	return print(randoms)



def text(string):
	lenght = len(string)
	mark = 0
	while mark < lenght:
		while len(liste) < len(response):
			mark = mark + 1
			liste.insert(mark, "_")
		return check(liste)



def check(value):
	global penality
	request = input("Dit une lettre: ")
	i = -1
	if penality != 12:
		if request in response:
			for x in response:
				i = i + 1
				if request == x:
					liste[i] = x
		else:
			print("Moins 1 vie")
			penality = penality + 1

 
		print("".join(liste) + " " +str(penality) + " Penality")
		if penality != 12:
			if not "_" in liste:
				print("Gagné, Jeu terminé")
				replay()
		else:
			print("Vous avez perdu")
			return replay()

		return text(response)

def replay():
	replay = input("Voulez vous refaire une partie ? Mettre oui ou non: ")
	if replay == "oui":
		text(response)
	else:
		return print("Sortie du programme")

text(response)
