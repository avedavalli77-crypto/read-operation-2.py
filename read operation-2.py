#open file and read its content
file = open('Codingal.txt','r')
print(file.read())
file.close()

#open file and read its beginning 8 characters
file = open('Codingal.txt','r')
file = open('Codingal.txt','r')
print(file.readline())
file.close()

#open in read mode and read 3 lines
file = open('Codingal.txt','r')
print("\n read first 1 line \n")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

#open in read mode and loop through the lines of the file
file = open('Codingal.txt','r')
print("\n read all lines using loop \n")
for line in file:
    print(line)
file.close    