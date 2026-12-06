
def step(n, button):
	if len(button) == 3:
		return n * 10 + int(button[1])
	if len(button) == 4 and button[1] == "*":
		return n * int(button[2])
	if len(button) == 4 and button[1] == "/":
		return n // int(button[2])
	if button == "[bksp]":
		return n // 10
	if button == "[oct]":
		s = oct(n)[2:]
		return int(s)
	if "->" in button:
		a = button[1]
		b = button[4]
		s = str(n)
		s = s.replace(a, b)
		return int(s)
	raise ValueError


def main(filename):
	with open(filename) as infile:
		tokens = infile.read().split()
	values = set()
	values.add(0)
	recurse(0, tokens, values, 3)
	print(sum(values))


def recurse(n, tokens, values, depth):

	if depth == 0:
		return

	for t in tokens:
		nextn = step(n, t)
		values.add(nextn)
		recurse(nextn, tokens, values, depth - 1)


main("05_input.txt")