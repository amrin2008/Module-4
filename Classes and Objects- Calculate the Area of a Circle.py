import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of circle:", round(area, 2))

r = float(input("Enter the radius: "))
obj = cse()
obj.mech(r)
