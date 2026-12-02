with open("02_input.txt") as infile:
	ins = infile.read().strip()

counts = dict()

for c in ins:
	try:
		counts[c] += 1
	except:
		counts[c] = 1

result = 0

# Note: this breaks if no "o" in the input.

result += counts.get("r", 0) * 6
result += counts.get("o", 0) * 6 - 1
result += counts.get("y", 0) * 6 - 1
result += counts.get("g", 0) * 6 - 1
result += counts.get("b", 0) * 6 - 1
result += counts.get("v", 0) * 6 - 1

print(result)

