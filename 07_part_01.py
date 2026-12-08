

def main(filename):

	with open(filename) as infile:
		lines = [line.strip() for line in infile.read().split("\n") if line.strip()]

	known = dict()
	todo = set()

	for line in lines:
		if "is at" in line:
			tokens = line.split()
			tag = tokens[0]
			x, y = [int(s) for s in tokens[3].split(",")]
			known[tag] = (x, y)
		else:
			todo.add(line)

	while True:

		for line in list(todo):

			tokens = line.split()

			if "from" in line:

				tag_to_place = tokens[0]
				tag_origin = tokens[4]

				if tag_origin in known:
					x, y = known[tag_origin]
					dx, dy = [int(s) for s in tokens[2].split(",")]
					known[tag_to_place] = (x + dx, y + dy)
					todo.discard(line)

			elif "is between" in line:

				tag_to_place = tokens[0]

				tag1 = tokens[3]
				tag2 = tokens[5]

				if tag1 in known and tag2 in known:
					x1, y1 = known[tag1]
					x2, y2 = known[tag2]
					x_avg = (x1 + x2) / 2
					x_avg = int(x_avg) if int(x_avg) == x_avg else x_avg
					y_avg = (y1 + y2) / 2
					y_avg = int(y_avg) if int(y_avg) == y_avg else y_avg
					known[tag_to_place] = (x_avg, y_avg)
					todo.discard(line)

		if "SHOVEL" in known:
			print(known["SHOVEL"])
			return


main("07_input.txt")
