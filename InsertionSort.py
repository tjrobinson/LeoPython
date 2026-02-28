def insort(unsortedList):
    sortedList = [0]
    print(unsortedList)
    for i in range(len(unsortedList)):
        print(unsortedList[i])
        inserted = False
        if not inserted:
            for x in range(len(sortedList)):
                print(x)
                if sortedList[x] > unsortedList[i]:
                    sortedList.insert(x, unsortedList[i])
                    print(sortedList)
                    inserted = True
                elif sortedList[x] == 0:
                    sortedList.insert(x, unsortedList[i])
                    print(sortedList)
                    inserted = True
    print(sortedList)

listIs = [7, 21, 85, 64, 98]
insort(listIs)
