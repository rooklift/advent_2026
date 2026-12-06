def parse(filename):
	with open(filename) as infile:
		raw = infile.read()

	# First lets just get all numbers that exist:

	conn = dict()
	foo = raw.replace("-", "\n").replace(",", "\n")
	for t in foo.split():
		if int(t) not in conn:
			conn[int(t)] = set()

	# Now actually store the connections:

	for line in raw.split("\n"):
		if not line.strip():
			continue
		left = int(line.split("-")[0])
		right = [int(t) for t in line.split("-")[1].split(",")]

		for r in right:
			conn[left].add(r)
			conn[r].add(left)

	return conn


def place_everything(conn, locations, to_place, square_length):

	while True:

		if len(to_place) == 0:
			break

		to_place_list = list(to_place)

		for pid in to_place_list:

			connected_ids = conn[pid]
			corner_flag = len(connected_ids) == 2
			edge_flag = len(connected_ids) == 3

			known_neighbour_points = []

			for neigh in connected_ids:
				if neigh in locations:
					known_neighbour_points.append(locations[neigh])

			if len(known_neighbour_points) > 0:
				loc = get_forced_location(locations, known_neighbour_points, square_length, corner_flag, edge_flag)
				if loc:
					locations[pid] = loc
					to_place.discard(pid)


def main(filename):

	conn = parse(filename)
	square_length = int(len(conn) ** 0.5)

	for x, y in ((0, 0), (0, square_length - 1), (square_length - 1, 0), (square_length - 1, square_length - 1)):

		maybe_dx = 1 if x == 0 else -1
		maybe_dy = 1 if y == 0 else -1

		for rot in (True, False):

			locations = dict()				# id -> (x,y)
			to_place = set(conn.keys())		# id

			for key, vals in conn.items():
				if len(vals) == 2:
					locations[key] = (x, y)
					vals_list = list(vals)
					if not rot:
						locations[vals_list[0]] = (x + maybe_dx, y)
						locations[vals_list[1]] = (x, y + maybe_dy)
					else:
						locations[vals_list[0]] = (x, y + maybe_dy)
						locations[vals_list[1]] = (x + maybe_dx, y)
					to_place.discard(key)
					to_place.discard(vals_list[0])
					to_place.discard(vals_list[1])
					break

			place_everything(conn, locations, to_place, square_length)

			x1, y1 = locations[1]
			x2, y2 = locations[2]
			x3, y3 = locations[3]

			dx1 = 47 - x1
			dy1 = 30 - y1

			dx2 = 29 - x2
			dy2 = 59 - y2

			dx3 = 56 - x3
			dy3 = 35 - y3

			if dx1 == dx2 == dx3 and dy1 == dy2 == dy3:

				x4, y4 = locations[2026]

				x4 += dx1
				y4 += dy1

				print("{},{}".format(x4, y4))






def orthogonals(point):
	x, y = point
	ret = set()
	ret.add((x - 1, y))
	ret.add((x + 1, y))
	ret.add((x, y - 1))
	ret.add((x, y + 1))
	return ret


def get_forced_location(locations, known_neighbour_points, square_length, corner_flag, edge_flag):

	# Stage 1: determine places where it could be, given the known neighbours.
	# Stage 2: discard any places where it can't be.
	# If there's 1 remaining place, return it.

	neighbours_of_neighbours = [orthogonals(point) for point in known_neighbour_points]

	stage1 = neighbours_of_neighbours[0].intersection(*neighbours_of_neighbours[1:])

	stage2 = []

	for point in stage1:
		if point in locations.values():
			continue
		x, y = point
		if x < 0 or x >= square_length or y < 0 or y >= square_length:
			continue
		if edge_flag:
			if x != 0 and y != 0 and x != square_length - 1 and y != square_length - 1:
				continue
			if (x == 0 or x == square_length - 1) and (y == 0 or y == square_length - 1):	# edge points are not corner points
				continue
		if corner_flag:
			if (x != 0 and x != square_length - 1) or (y != 0 and y != square_length - 1):
				continue
		stage2.append(point)

	if len(stage2) == 1:
		return stage2[0]
	else:
		return None


main("06_input.txt")


