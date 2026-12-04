n = int(input())
people = list(range(1, n + 1))
i = 0
while len(people) > 1:
    i = (i + 1) % len(people)
    people.pop(i)
print(people[0])
