with open("02_input.txt") as infile:
	ins = infile.read().strip()

dist = 0

current = "r"

double = "roygbvroygbv"

for c in ins:
	foo = double.index(current)
	bar = double[foo+1:]
	dist += bar.index(c) + 1
	current = c

print(dist)
