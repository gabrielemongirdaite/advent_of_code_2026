#not generalised solution
import networkx as nx
import matplotlib.pyplot as plt


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    ids = []
    for i in lines:
        connected = i.split('-')
        c = [int(i) for i in connected[1].split(',')]
        d = [int(connected[0])]+c
        ids.append(d)
    return ids


def connections(grid):
    dct = {}
    for i in grid:
        for j in i[1:]:
            if i[0] in dct:
                dct[i[0]].append(j)
            else:
                dct[i[0]] = []
                dct[i[0]].append(j)
            if j in dct:
                dct[j].append(i[0])
            else:
                dct[j] = []
                dct[j].append(i[0])
    return dct


def outer_graph(outer, grid):
    graph = nx.Graph()
    for i in outer:
        for j in grid[i]:
            if j in outer:
                graph.add_edge(i, j, weight=1)
    return graph


def add_nodes_to_graph(grid):
    graph = nx.Graph()
    for i in grid:
        for j in i[1:]:
            graph.add_edge(i[0], j, weight=1)
    return graph


lights = read_file('input_day6.txt')
#get outer edges
d = connections(lights)
outer = []
for i in d:
    if len(d[i]) == 3:
        outer.append(i)

g = outer_graph(outer, d)

# # 2. Draw the graph (with_labels=True is the default here)
# nx.draw_networkx(
#     g,
#     node_color="skyblue",
#     node_size=800,
#     font_weight="bold",
# )
#
# # 3. Display the plot
# plt.axis("off")  # Removes the outer border box
# plt.show()
#
vertixes = [971, 640, 1327, 1227, 804, 1053, 1242, 1537]
#
for i in vertixes:
    for j in vertixes:
        try:
            print(i, j, nx.shortest_path(g, i, j)[19])
        except:
            pass

# for i in vertixes:
#     print(i, d[i])

#get 4 corners
# vert = []
# for i in d:
#     if len(d[i]) == 2:
#         vert.append(i)
# print(vert)

#get middle
full_graph = add_nodes_to_graph(lights)
print(nx.shortest_path(full_graph, 1314, 640)[20])

# 1145-1414
# 98-495


#get two vertical
verticals = nx.shortest_path(full_graph, 1145, 1414), nx.shortest_path(full_graph, 98, 495)
horizontal_lines = []
for i in range(0, len(verticals[0])):
    horizontal_lines.append(nx.shortest_path(full_graph, verticals[0][i], verticals[1][i]))
    print(nx.shortest_path(full_graph, verticals[0][i], verticals[1][i]))

#then I pasted to google sheets and found coordinates there. Answer: 32,44
