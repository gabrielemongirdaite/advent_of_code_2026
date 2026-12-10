import time
import networkx as nx
import matplotlib.pyplot as plt


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    graph = nx.Graph()
    robot = []
    shelter = []
    max_y = len(lines) - 1
    max_x = len(lines[0]) - 1
    for y, i in enumerate(lines):
        for x, j in enumerate(i):
            if j != '#':
                if j == '@':
                    robot.append((x, y))
                elif j == 'S':
                    shelter.append((x, y))
                j_above = (x, y - 1)
                j_down = (x, y + 1)
                j_left = (x - 1, y)
                j_right = (x + 1, y)
                if j_above[1] >= 0 and lines[j_above[1]][j_above[0]] != '#':
                    graph.add_edge((x, y), j_above)
                if j_down[1] <= max_y and lines[j_down[1]][j_down[0]] != '#':
                    graph.add_edge((x, y), j_down)
                if j_left[0] >= 0 and lines[j_left[1]][j_left[0]] != '#':
                    graph.add_edge((x, y), j_left)
                if j_right[0] <= max_x and lines[j_right[1]][j_right[0]] != '#':
                    graph.add_edge((x, y), j_right)
    return graph, robot, shelter


start_time = time.time()
g, r, s = read_file('input_day10_one.txt')

cost = 0
for i in r:
    for j in s:
        try:
            print(i, len(nx.shortest_path(g, i, j))-1)
            cost += len(nx.shortest_path(g, i, j))-1
        except:
            pass

print('1st part answer: ' + str(cost))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

start_time = time.time()
print('2nd part answer: ' + str())
print("--- %s seconds for 2nd part---" % (time.time() - start_time))

# # 2. Draw the graph (with_labels=True is the default here)
# nx.draw_networkx(
#     g,
#     node_color="skyblue",
#     node_size=80,
# )
#
# # 3. Display the plot
# plt.axis("off")  # Removes the outer border box
# plt.show()
