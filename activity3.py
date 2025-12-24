values = {"india":"0091","australia":"0025","nepal":"00977"}
ok = 0
input = input("input the country:")
for i in values:
    if i == input:
        print(F"the code is {values[i]}")
        ok = 1

if ok == 0:
    print(F"didnt found country {input}")