cases = int(input())
resolve = []
case = []
for x in range(cases):
    case.append([float(i) for i in (input().split())])
resolve.append(case)
results = []
for y in range(len(resolve[0])):
    n1 = resolve[0][y][0]
    n2 = resolve[0][y][1]
    n3 = resolve[0][y][2]
    media = (n1 * 2 + n2 * 3 + n3 * 5)/10.0
    results.append(media)
for z in results:
    print('{:.1f}'.format(z))