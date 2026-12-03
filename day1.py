list_base = []
true_dico = {}

with open("input_day1.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        value = int(ligne.strip())
        if value in true_dico:
            true_dico[value] += 1
        else:
            true_dico[value] = 1

first = (None, 0)
second = (None, 0)
third = (None, 0)

for val in true_dico.items():
    print(val)
    if val[1] > first[1]:
        third = second
        second = first
        first = val
    elif val[1] > second[1]:
        third = second
        second = val
    elif val[1] > third[1]:
        third = val

print(first[0] * second[0] * third[0])
