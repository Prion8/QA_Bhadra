# f=open("demo.txt")
# print(f.read())
# f.close()


# open and close file with statement
with open("demo.txt") as f:
    print(f.read())
    #print(f.readline()) # read only one line of paragraph

with open("demo.txt") as f:
    print(f.read(10)) #read only 10 words including spaces