# Lists Loops Strings Practice
# Mr. Scott
# Dec 8, 2026
# --- Practice for Python Quiz 2 ---

# 2 Types of Collections (cs20)
# lists     strings
foods = ["apple","banana","cantaloupe","dragonfruit"]
#           0        1         2             3
#          -4       -3        -2            -1
city = "Saskatoon"
#       012345678
#  also negative indices for strings

# 1. Recap looping through Collection
# LOOP BY ITEM
#  - simplest, but don't have access
#    to the position of any item

#   loopvar      collection
for  item    in   foods:
    print(item)

for  letter  in  city:
    print(letter) 

# LOOP BY INDEX
#  - loop through numbers that
#    represt all the valid indices
for i in range(len(foods)): #[0,1,2,3...
    item = foods[i]
    if i < 2:
        print(item.upper())
    else:
        print(item.capitalize())

# SLICING:  get a sub-list  or a sub-string
# name_of_collection[start:end]
#                     inc : exc
# name_of_collection[:end]
#   - slices from pos 0 up to end (excl)

# name_of_collection[start:]
#   - slice from start to very end 
print(city[3:8])

print("-----------EXERCISE HERE-----------")

#5 Minute Challenge
new_list = [11, 33, 55, 77, 99, 121, 143]
#            0   1   2   3   4    5    6   7
new_word = "Centennial Collegiate"
#           0123456789

# Print out the following via slicing:
# 1. [77, 99, 121, 143]
print(new_list[3:])
# 2. "l C"
print(new_word[9:12])
# 3. "Collegiate"
print(new_word[11:])
