with open("01_input.txt") as infile:
	vals = [int(line.strip()) for line in infile.read().split("\n") if line.strip()]

counts = dict()

for val in vals:
	try:
		counts[val] += 1
	except:
		counts[val] = 1

keys = list(counts.keys())

keys.sort(key = lambda x: counts[x], reverse = True)

p1 = 1
p2 = 1
for n in range(3):
	p1 *= keys[n]
	p2 *= keys[-(n + 1)]

print(p1)
print(p2)
