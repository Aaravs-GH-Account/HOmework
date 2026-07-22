numbers=r"c:/Users/kidsLogin/Desktop/Python Learning File/pgzrun/Sum of Numbers/numbers.txt"
total=0
file=open(numbers,'r')
for line in file:
    total=total+int(line)
file.close()
print(total)