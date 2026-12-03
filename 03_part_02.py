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


def printout(width, height, x1, y1, x2, y2, x3, y3, x4, y4):
	for y in range(height):
		for x in range(width):
			if (x, y) in [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]:
				print("#", end="")
			else:
				print(".", end="")
		print()
	print()


def main():

	grid, width, height = parse("03_input.txt")

	result = 0

	for x1 in range(width):
		for y1 in range(height):

			for i in range(1, width):

				x2 = x1 + i
				y3 = y1 + i

				if x2 >= width or y3 >= height:
					break

				for j in range(0, height):

					y2 = y1 + j
					x3 = x1 - j
					x4 = x2 - j
					y4 = y1 + i + j

					if x2 >= width or x3 >= width or x4 >= width or y2 >= height or y3 >= height or y4 >= height:
						break

					if x2 < 0 or x3 < 0 or x4 < 0 or y2 < 0 or y3 < 0 or y4 < 0:
						break

					if grid[x1][y1] != "#" or grid[x2][y2] != "#" or grid[x3][y3] != "#" or grid[x4][y4] != "#":
						continue

					# printout(width, height, x1, y1, x2, y2, x3, y3, x4, y4)

					result += 1


	print(result)


main()
