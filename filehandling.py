try:
    f = open("efe.txt","x")
# r = read, a = append, w = write, x = create
except:
    print("böyle bi dosya zaten var")
for i in range(20):
    with open("efe.txt","a") as f:
        f.write("hamza ")

f = open("efe.txt" , "r", encoding = 'utf-8' )
print(f.read())

arr = []
arr = "Hamza Irmak Irmak "\
      "Hamza Irmak Irmak"

newStr = arr.split(" ")
for i in newStr:
    print(i)

#encoding = (utf-8)


