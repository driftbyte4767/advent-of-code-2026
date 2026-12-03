frequencies = {}

with open("input_day1.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        value = int(ligne.strip())
        if value in frequencies:
            frequencies[value] += 1
        else:
            frequencies[value] = 1


# STEP 2

first = (None, float("inf"))
second = (None, float("inf"))
third = (None, float("inf"))

for val in frequencies.items():
    if val[1] < first[1]:
        third = second
        second = first
        first = val
    elif val[1] < second[1]:
        third = second
        second = val
    elif val[1] < third[1]:
        third = val

print(first[0] * second[0] * third[0])


# STEP 1

first = (None, 0)
second = (None, 0)
third = (None, 0)

for val in frequencies.items():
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
