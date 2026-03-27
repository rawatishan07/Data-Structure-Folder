array = [5, 2, 7, 4, 9]
n = len(array)
for i in range (1, n):
    insert_index = i
    current_value = array.pop(insert_index)
    for j in range (i-1, -1, -1):
        if(array[j] > current_value):
            insert_index = j
    array.insert(insert_index, current_value)
print(array)

# Insertion sort mai hum values ko compare karte hai aur phir jo bhi value choti hoti hai usse hum aage wale indexs mai insert karwa lete hai. Time Complexity is O(n^2)