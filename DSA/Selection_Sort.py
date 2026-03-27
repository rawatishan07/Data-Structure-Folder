array = [8, 6, 1, 9, 5]
n = len(array)
for i in range(n-1):
    min_index = i
    for j in range(i+1,n):
        if(array[min_index] > array[j]):
            min_index = j
    min_value = array.pop(min_index)
    array.insert(i, min_value)
print(array)

# Selection Sort mai hum array mai sabse chote number ko find karte hai aur yahan pe mai uss value ke index ko min_value ke variable mai store kar raha hoon array se pop karwa ke aur phir baad mai phir se usse starting mai insert kar raha hoon. Time Complexity is O(n^2).