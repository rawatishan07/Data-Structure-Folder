array = [6, 3, 8, 1, 9]
n = len(array)
for i in range(n-1):
    for j in range(n-i-1):
        if(array[j] > array[j+1]):
            array[j], array[j+1] = array[j+1], array[j]
print(array)

# Bubble sort mai phele 2 numbers ko compare karte hai condition laga ke, agar condition true nikli toh values ek dusre se swap kar dete hai, nahi toh next iteration ki taraf badhte hai. jab ek baar j ki saari iterations ho jaati hai tab i ki ek iteration hoti hai. Time Complexity is O(n^2).