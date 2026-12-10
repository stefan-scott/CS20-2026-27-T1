# Loops Lists Strings
# Mr. Scott
# Dec 8, 2026
# ---- Practice for Python Quiz 2 ----

# 2 Types of Collections (cs20)
#  lists    strings
foods = ["apple", "banana", "cantaloupe", "dragonfruit"]
#           0         1          2              3
#           -4        -3         -2            -1 
  
city = "Saskatoon"
#       012345678    #range(9) = [0,1,2,3,4,5,6,7,8]
# also have negative indices for strings

# Recap Looping Through Collection
# 1. LOOP BY ITEM
#   - simplest, but don't know WHERE
#   - elements are located (specifically)

#   loopvar    collection
for  item  in  foods:
    print(item)

for letter in city:
    print(letter)

# 2. LOOP BY INDEX
# - loop through numbers representing
# - all the valid positions
for i in range(len(foods)): #[0, 1, 2, 3]
    item = foods[i]
    if i < 2:
        print(item.upper())
    else:
        print(item)

# SLICING: getting sub-list or sub-string
# name_of_collection[start:end]
#                   [ incl:excl]

# name_of_collection[:end]
#  - goes from pos 0 
#
# name_of_collection[start:]
#  -slices from start and carries
#   on until no more elements

# 5 Minute Challenge
new_list = [11, 33, 55, 77, 99, 121, 143]
#            0   1   2   3   4   5    6   7
new_string = "Centennial Collegiate"
#             0123456789 11
# Print out via Slicing
# 1. [77,99,121,143]
print( new_list[3:7] )
# 2. "l C"
print( new_string[9:12] )
# 3. "Collegiate"
print( new_string[11:] )

