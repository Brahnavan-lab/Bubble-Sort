list = [24,5,19,65,79]
swap = 0
sort = False
while swap >= 0 and sort == False:
    for i in range(1,len(list)-1):
        if list[i] < list[i-1]:
            temp = list[i]
            list[i] = list[i-1]
            list[i-1] = temp
            swap +=1
    if swap >= 1:
        sort = False
        swap = 0
    elif swap == 0:
        sort = True

print(list)