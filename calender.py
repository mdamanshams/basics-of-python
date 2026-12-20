d =int (input("Enter date : "))
mc =int (input("Enter month code : "))
cc =int (input("enter century code :"))
y =int (input("Enter year code :"))
ly =int(input("enter leap year code:"))
#if (remender == 2):
 #
 #    ly=year%4
day = (d + mc+cc+y+ly)%7
print("day of the week is :",day)