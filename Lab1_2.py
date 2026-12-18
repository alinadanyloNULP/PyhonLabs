x1 =float(input("Enter x1: "))
y1 =float(input("Enter y1: "))
x2 =float(input("Enter x2: "))
y2 =float(input("Enter y2: "))

side_x = abs(x2 - x1)
side_y = abs(y2 - y1)

perimeter = 2 * (side_x + side_y)
area = side_x * side_y

print("Perimeter:", perimeter)
print("Area:", area)

