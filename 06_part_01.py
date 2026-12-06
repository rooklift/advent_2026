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


def main(filename):

	conn = parse(filename)			# id -> set of connected ids
	locations = dict()				# id -> (x,y)
	to_place = set(conn.keys())		# id

	square_length = int(len(conn) ** 0.5)

	# Find any corner and put it at (0,0):

	for key, vals in conn.items():
		if len(vals) == 2:
			locations[key] = (0,0)
			vals_list = list(vals)
			locations[vals_list[0]] = (1,0)
			locations[vals_list[1]] = (0,1)
			to_place.discard(key)
			to_place.discard(vals_list[0])
			to_place.discard(vals_list[1])
			break

	# And anneal everything:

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

	mid = square_length // 2

	for key, value in locations.items():
		if value == (mid, mid):
			return key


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


print(main("06_input.txt"))


