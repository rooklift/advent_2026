def main(filename):

	with open(filename) as infile:
		lines = infile.read().split("\n")

	for line in lines:

		if "Seed" in line:
			seed = line.split()[1].strip()

		elif "start" in line:
			start = int(line.split()[2])

		elif "length" in line:
			length = int(line.split()[2])

	n = 0
	s = seed
	while True:
		n += 1
		s = step(s, n)
		if len(s) > start + length + 1:
			break

	print(s[start - 1 : start + length - 1])


def step(s, n):
	sub = s[n - 1 : n + n - 1]
	sub = sub[::-1]
	return s + sub


main("08_input.txt")
