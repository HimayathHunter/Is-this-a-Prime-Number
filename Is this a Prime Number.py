lower = int(input("Please enter a number as the lower range:"))
higher = int(input("Please enter a number as the higher range:"))
print("Prime numbers b/w", lower, "and", higher, "are")

for num in range(lower,higher,1):
    if num>1:
        for i in range(2,num):
            if(num%i)==0:
               break
        else:
         print(num)

