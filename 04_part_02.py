with open("04_input.txt") as infile:
	lines = [line.strip() for line in infile.read().split("\n") if line.strip()]

def check_sub(line, sub):
	for i, c in enumerate(line):
		if c == "?":
			continue
		for n in range(i + sub, len(line), sub):
			if line[n] != c and line[n] != "?":
				return False
	return True

result = 0

line = "".join(lines)

for sub in range(1, len(line) + 1):
	if check_sub(line, sub):
		result += sub
		# print(sub, line)
		break


print(result)
