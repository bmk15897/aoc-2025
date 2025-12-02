
# Part 1:
# read input from file
# read instructions one by one
# the dial starts at 50
# the dial is from 0 to 99 and it is circular
# set a counter to 0
# to move left of right, we will have to use modulo operator
# whenever we hit 0, we increment the counter
# print the counter


fpath = "/Users/bharatikulkarni/Documents/AOC2025/input-day1.txt"

ptr = 50
counter = 0
with open(fpath, "r") as file:
    for line in file:
        if line.startswith("L"):
            ptr = (ptr-int(line[1:])) % 100
        else:
            ptr = (ptr+int(line[1:])) % 100
        if ptr == 0:
            counter += 1
print(counter)

# Part 2:
# read input from file
# read instructions one by one
# the dial starts at 50
# the dial is from 0 to 99 and it is circular
# set a counter to 0
# to move left of right, we will have to use modulo operator
# whenever we hit 0, we increment the counter. Even if we cross 0, we increment the counter
# print the counter

fpath = "/Users/bharatikulkarni/Documents/AOC2025/input-day1.txt"
ptr = 50
counter = 0
with open(fpath, "r") as file:
    
    for line in file:
        amount = int(line[1:])
        old_ptr = ptr
        if line.startswith("L"):
            # Count full rotations (each crosses 0 once)
            counter +=  amount // 100
            remainder = amount % 100
            if remainder != 0:
                # Check if we cross 0 with the remainder
                counter +=  1 if ((ptr - remainder) <= 0 and old_ptr != 0) else 0
            ptr = (ptr - amount) % 100
        else:
            # Count full rotations (each crosses 0 once)
            counter += amount // 100
            
            remainder = amount % 100
            if remainder != 0:
                # Check if we cross 0 with the remainder
                counter +=  1 if ((ptr + remainder) >= 100 and old_ptr != 0) else 0
            ptr = (ptr + amount) % 100
print(counter)