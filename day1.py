list_base = []

with open("input_day1.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        list_base.append(ligne.strip())

print(list_base)

occurence_dico = {}

for val in list_base:
    if val in occurence_dico:
        occurence_dico[val] += 1
    else:
        occurence_dico[val] = 1

sorted_dict = dict(
    sorted(occurence_dico.items(), key=lambda item: item[1], reverse=True)
)
print(sorted_dict)

resultat = 1
for key in list(sorted_dict.keys())[:3]:
    resultat *= int(key)

print(resultat)