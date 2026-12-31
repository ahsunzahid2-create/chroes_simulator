# WAP uisng while loop,
#  to print the multiplication table of a number given by user



num = int(input('Chosse a number for making its multiplication table!!!'))

count = 0

while count<10:
    count=count+1
    print(num,'*',count,'=',num*count)