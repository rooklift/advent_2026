import math

def main(filename):

	with open(filename) as infile:
		lines = infile.read().split("\n")

	for line in lines:

		if "Seed" in line:
			seed = line.split()[1].strip()

		elif "start" in line:
			start = int(line.split()[2]) + 100_000_000_000_000

		elif "length" in line:
			length = int(line.split()[2])

	s = ""

	for n in range(start, start + length):
		s += char_at(n, seed)

	print(s)


# Claude...
def source(n, seed_length):
	p = n - seed_length
	k = (math.isqrt(8 * p - 7) + 1) // 2
	return k * (k + 3) // 2 - p


def char_at(n, seed):		# 1-indexed, not zeroth indexed
	if n <= len(seed):
		return seed[n - 1]
	foo = source(n, len(seed))
	return char_at(foo, seed)


main("08_input.txt")
