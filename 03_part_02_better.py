def new_2d_array(width, height, default = None):
	ret = []
	for x in range(width):
		ret.append([])
		for y in range(height):
			ret[x].append(default)
	return ret

def parse(filename):
	with open(filename) as infile:
		raw = infile.read()
	lines = [line.strip() for line in raw.split("\n") if line.strip()]
	width = len(lines[0])
	height = len(lines)
	ret = new_2d_array(width, height)
	for y, line in enumerate(lines):
		for x, c in enumerate(line):
			ret[x][y] = c
	return ret, width, height

def main():

	grid, width, height = parse("03_input.txt")

	points = set()
	result = 0

	for x in range(width):
		for y in range(height):
			if grid[x][y] == "#":
				points.add((x, y))

	for one in points:
		for two in points:

			# Only do it if two is strictly to the right and at least as far down.

			x1, y1 = one
			x2, y2 = two

			if x2 <= x1 or y2 < y1:
				continue

			dx = x2 - x1
			dy = y2 - y1

			x3 = x1 - dy
			y3 = y1 + dx

			x4 = x3 + dx
			y4 = y3 + dy

			if (x3, y3) in points and (x4, y4) in points:
				result += 1


	print(result)


main()
