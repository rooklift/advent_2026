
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
	todo = [0]
	i = -1
	while True:
		i += 1
		if i >= len(todo):
			break
		n = todo[i]
		for t in tokens:
			nextn = step(n, t)
			if nextn < 10000 and nextn not in values:
				values.add(nextn)
				todo.append(nextn)


	print(sum(values))


main("05_input.txt")
