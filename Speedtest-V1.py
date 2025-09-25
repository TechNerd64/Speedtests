#Version #1; this is the first and unoptimized version 
# A simple speed test for the python interpretor

# Prerequitsites
import os
import time

# Pre-Loop
count = int(input("What number would you like the speedtest to count to?"))
full_count = 0
start_time = time.time()

#Loop
while full_count != count:
    full_count = full_count + 1
    print(full_count)
    continue

end_time = time.time()
elapsed_time = end_time - start_time
print(elapsed_time)