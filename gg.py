from idlelib.iomenu import encoding

from ff import *
counter = 0
for i in ertug:
    print(i['date'])
    counter += 1
    print(counter)

cnt = 0
for i in ertug:
    try:
        x= i['status']
        print(type(x))
        cnt += 1
        if x.startswith("big"):
            cnt+= 1
            print(i)
            with open("efe.txt", "a", encoding= 'utf-8') as f:
                f.write(f"{i}")

        else:
            pass
    except:
        pass
    print(cnt)


    #txt = i['status']
    #if txt.startswith("Big"):
     #   cnt += 1
      #  print(counter)

#print(f"There is " +cnt+ " statuses starts with big")

#x.startswith("Big")

