


# append - > part 3 

handle = open("file.txt" , "a")
handle.write("This is a New line added later. \n")
handle.close()



            
# with statement -> part 4 

with open("file.txt", "r") as handle:
    for line in handle :
        print(line.strip())




