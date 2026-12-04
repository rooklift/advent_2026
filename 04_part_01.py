with open("04_input.txt") as infile:
	lines = [line.strip() for line in infile.read().split("\n") if line.strip()]

def get_colours(line):
	foo = set()
	for c in line:
		foo.add(c)
	foo.discard("?")
	return foo

# -----------------------------------------------------------------------------

result = 0

for line in lines:

	colours = get_colours(line)

	if len(colours) == 0:
		result += 1
		continue

	for sub in range(1, len(line) + 1):
		ok = True
		for i, c in enumerate(line):
			if c == "?":
				continue
			for n in range(i + sub, len(line), sub):
				if line[n] != c and line[n] != "?":
					ok = False
		if ok:
			result += sub
			# print(sub, line)
			break


print(result)
