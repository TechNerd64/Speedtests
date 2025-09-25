#Version #2; This was optimized to use lists
# A simple speed test for the python interpretor

# Prerequitsites
import os
import time

# Pre-Loop
total_count = int(input("What number would you like the speedtest to count to?"))
current_count = 0
myList = []
start_time = time.time()

#Loop
while current_count != total_count:
    myList.append(current_count)
    current_count += 1
    continue

end_time = time.time()
elapsed_time = end_time - start_time
print(myList)
print(elapsed_time)