import math

print(" ")
print("N1")

a = 0
b = 0
while True:
    try:
        a = int(input("shemoitane 1 ricxvi --> "))
        b = int(input("shemoitane 2 ricxvi --> "))
        print(a / b)
        break

    except:
        print("mokled erroria da rame sxva shemoitane")


print(" ")
print("N2")

def gayofa(a, b):
    try:

        return a / b

    except ZeroDivisionError:
        return "0ze gayofa ar sheidzleba >:( "

    except :
        return "mokled erroria da rame sxva shemoitane"


a = int(input("shemoitane 1 ricxvi --> "))
b = int(input("shemoitane 2 ricxvi --> "))
print(gayofa(a,b))


print(" ")
print("N3")

listi_ra = [0,1,2,3,4]

try:
    print(listi_ra[5])

except IndexError:
    print("mag index ze monacemi ar arsebobs")


print(" ")
print("N4")



try:
    file1 = open("myresult.txt", "r")
    print(file1.readline())
    file1.close()

except FileNotFoundError:
    print("egeti faili ver vipove me")

print(" ")
print("N5")

x = 0
x1 = 0
x2 = 0
a = int(input("shemoitane a ricxvi  ax2+bx+c=0  --> "))
b = int(input("shemoitane b ricxvi  ax2+bx+c=0  --> "))
c = int(input("shemoitane c ricxvi  ax2+bx+c=0  --> "))

try:
    d = (b**2) - (4*a*c)

    if d < 0:
        print("fesvi araa")
    elif d == 0:
        x = ("x = " , -b / (2*a))
        print(x)
    elif d > 0:
        x1 = (-b - math.sqrt(d)) / (2*a)
        x2 = (-b + math.sqrt(d)) / (2*a)
        print("x1 = " , x1)
        print("x1 = " , x2)

except ValueError:
    print("ricxvebi shemoitane mxolod ")

except ZeroDivisionError:
    print("0ze gayofa ar sheidzleba >:( nu mishli nervebs")

except OverflowError:
    print("raambavia ")


print(" ")
print("N6")

a = int(input("shemoitane 1 gverdi --> "))
b = int(input("shemoitane 2 gverdi --> "))
c = int(input("shemoitane 3 gverdi --> "))

if a + b > c:
    print((a + b + c ) / 3)

else:
    raise ValueError("samkutxedis gverdebis sigrdzeebis wess ar akmayofilebs es ricxvebi")