# crete a new file
new_file = open('Python/Codingal.txt','x')
new_file.close()

import os
print("Checking if my_file exists or not....")
if os.path.exists("Python/Codingal.txt"):
    os.remove("Python/Codingal.txt")
else:
    print("The file does not exists")

my_file = open("Python/Codingal.txt","w")
my_file.write("Hi! I am penguin and I am 1 yr old.")
my_file.close()



