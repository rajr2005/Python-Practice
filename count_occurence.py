list = [1, 2, 2, 3, 1, 4, 2]
new = []

for i in range(len(list)):
    if list[i] not in new:
        count = 0
        for j in range(len(list)):
            if list[i] == list[j]:
                count += 1
        print(list[i], "appears", count, "times")
        new.append(list[i])
