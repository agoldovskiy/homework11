from math import hypot
from random import randint
import heapq

print ("\033c")

#radius = int(input("radius: "))
radius = 50

class Edge():
    def __init__(self):
        self.type = {"A": [250, 1000],
                     "B": [170, 900],
                     "C": [150, 750]}
        
class Point():
    def __init__(self, name, x, y, type):
        self.name = name
        self.cords = (x, y)
        self.type = type

    def __lt__(self, other):
        types = {"A": [250, 1000, 100],
                     "B": [170, 900, 100],
                     "C": [150, 750, 100]}
        if types[self.type][0] < types[other.type][0]:
            return True
        return False

class DataCentre():
    def __init__(self, points, radius, start):
        self.radius = radius
        self.points = points
        self.edges = {}

        self.starting_point = start
        for point in points:
            for point2 in points:
                if point != point2:
                    if point in self.edges:
                        self.edges[point].append((point2, calculate_dist(point, point2)))
                    else:
                        self.edges[point] = [(point2, calculate_dist(point, point2))]

    def calculate_sum(self):
        summ = set()
        for point in self.edges:
            for edge in self.edges[point]:
                summ.add(edge[1])
        return sum(summ)
    

def calculate_dist(p1, p2):
    deltaX = p1.cords[0] - p2.cords[0]
    deltaY = p1.cords[1] - p2.cords[1]
    return 5*(hypot(deltaX, deltaY))

def calculate_weight(dist, p1):
    types = {"A": [250, 1000, 100],
            "B": [170, 900, 100],
            "C": [150, 750, 100]}
    return dist*types[p1.type][1]
    
def point_to_graph_assignment(points, radius):
    def get_points_in_r(center, points, radius):
        types = {"A": [250, 1000, 100],
                "B": [170, 900, 100],
                "C": [150, 750, 100]}
        result = []
        total_sum = 0
        for point in sorted(points):
            if calculate_dist(center, point) <= radius and (total_sum + types[point.type][0]) < 1024:
                result.append(point)
                total_sum += types[point.type][0]
        return result

    centers = []

    while points:
        maxlen = 0
        points_for_deletion = []
        for point in points:
            if len(get_points_in_r(point, points, radius)) > maxlen:
                maxlen = len(get_points_in_r(point, points, radius))
                points_for_deletion = get_points_in_r(point, points, radius)
                newCenter = DataCentre(points_for_deletion, radius, point)
        for i in points_for_deletion:
            points.remove(i)
        centers.append(newCenter)
    return centers



magaz = Point("Pyatorochka", 3, 8, "B")
ploshadka = Point("ploshadka", 11, 3, "C")
zavod = Point("zavod", 6, 6, "A")
points = []
points.append(magaz)
points.append(ploshadka)
points.append(zavod)

for i in range(3):
    rngX = randint(-10, 10)
    rngY = randint(-10, 10)
    rngType = randint(0, 2)
    types = ["A", "B", "C"]
    newpoint = Point(str(i), rngX, rngY, types[rngType])
    points.append(newpoint)

for point in points:
    for point2 in points:
        if point != point2:
            print (f"{point.name} - {point2.name} : {calculate_dist(point, point2)}")


datacenters = (point_to_graph_assignment(points, radius))
print("\n", datacenters, "\n")

def prim(graph: DataCentre):
    mst = {}
    visited = set()
    heap = []

    if graph.starting_point not in graph.edges:
        return mst

    visited.add(graph.starting_point)

    for neighbor, weight in graph.edges[graph.starting_point]:
        heapq.heappush(heap, (calculate_weight(weight, neighbor), graph.starting_point, neighbor))

    while heap:
        weight, start, end = heapq.heappop(heap)
        if end not in visited:
            visited.add(end)
            if start in mst:
                mst[start].append((end, weight))
            else:
                mst[start] = [(end, weight)]
            for neighbor, weight in graph.edges[end]:
                if neighbor not in visited:
                    heapq.heappush(heap, (calculate_weight(weight, neighbor), end, neighbor))

    return mst

for datacentre in datacenters:
    datacentre.edges = prim(datacentre)
    datacentre.summ = datacentre.calculate_sum()
    print (f"итоговая стоимость центра - {datacentre.summ} рублей")

print("Если 0 рублей, значит центр - 1 датчик")