list_base = []
true_dico = {}

with open("input_day1.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        if ligne.strip() in true_dico:
            true_dico[ligne.strip()] += 1
        else:
            true_dico[ligne.strip()] = 1

sorted_liste = sorted(true_dico.items(), key=lambda item: item[1], reverse=True)
print(sorted_liste[:3])

answer = 1
for val in sorted_liste[:3]:
    answer *= int(val[0])

print(answer)