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

	result = 0

	for x in range(width):
		for y in range(height):
			if grid[x][y] == "#":
				for n in range(1, 1000):
					if x + n >= width or y + n >= height:
						break
					if grid[x + n][y] == "#" and grid[x][y + n] == "#" and grid[x + n][y + n] == "#":
						result += 1

	print(result)


main()
