import networkx as nx
import time
import matplotlib.pyplot as plt
from networkx.drawing.nx_agraph import graphviz_layout
import math
from copy import deepcopy


def split_instructions(i, exact, btwn, frm, nodes):
    l = i.split(' ')
    if "at" in i:
        tmp = [l[0], int(l[-1].split(',')[0]), int(l[-1].split(',')[1])]
        if tmp not in exact:
            exact.append(tmp)
            nodes.append([l[0]])
    elif "from" in i:
        tmp = [l[0], l[-1], int(l[2].split(',')[0]), int(l[2].split(',')[1])]
        if tmp not in frm:
            frm.append(tmp)
            nodes.append([l[0], l[-1]])
    else:
        tmp = [l[0], l[-1], l[-3]]
        if tmp not in btwn:
            btwn.append(tmp)
            nodes.append(tmp)
    return exact, btwn, frm, nodes


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    exact = []
    btwn = []
    frm = []
    nodes = []
    for i in lines:
        exact, btwn, frm, nodes = split_instructions(i, exact, btwn, frm, nodes)
    return exact, btwn, frm, lines, nodes


def create_graph(instructions):
    graph = nx.Graph()
    exact = instructions[0]
    btwn = instructions[1]
    frm = instructions[2]
    for i in exact:
        graph.add_node(i[0])
    for i in btwn:
        graph.add_edge(i[0], i[1])
        graph.add_edge(i[0], i[2])
    for i in frm:
        graph.add_edge(i[0], i[1])
    return graph


def create_digraph(exact, btwn, frm):
    graph = nx.DiGraph()
    for i in exact:
        graph.add_node(i[0])
    for i in btwn:
        graph.add_edge(i[0], i[1])
        graph.add_edge(i[0], i[2])
    for i in frm:
        graph.add_edge(i[0], i[1])
    return graph


def find_out_in_degree(g):
    out_d = dict(g.out_degree())
    in_d = dict(g.in_degree())
    return out_d, in_d


def find_instruction(frm_p, t_p, frm):
    for ind, i in enumerate(frm):
        if frm_p in i and t_p in i:
            return (frm[ind][2], frm[ind][3]), ind


def find_coordinate(point, exact):
    for ind, i in enumerate(exact):
        if i[0] == point:
            return (i[1], i[2]), ind
    return (-1, -1), 0


def find_between_point(point, b_p, btwn):
    for ind, i in enumerate(btwn):
        if point in i and b_p in i:
            return i[1] if i[1] != b_p and i[1]!=point else i[2], ind


def update_point(point, g, exact, frm, btwn, od, deleted_points):
    for i in g:
        if i not in deleted_points:
            if g.has_edge(i, point):
                if od[i] == 1:
                    coord_adj, to_delete_frm = find_instruction(i, point, frm)
                    point_coord, to_delete = find_coordinate(point, exact)
                    if point_coord != (-1, -1):
                        #print([i, coord_adj[0] + point_coord[0], coord_adj[1] + point_coord[1]])
                        exact.append([i, coord_adj[0] + point_coord[0], coord_adj[1] + point_coord[1]])
                        deleted_points.append(point)
                        del exact[to_delete]
                        del frm[to_delete_frm]
                else:
                    try:
                        other_btwn_poit, btwn_del = find_between_point(point, i, btwn)
                        point_coord, to_delete = find_coordinate(point, exact)
                        if point_coord != (-1, -1):
                            other_btwn_point_coord, to_delete_other_btwn = find_coordinate(other_btwn_poit, exact)
                            if other_btwn_point_coord!= (-1, -1):
                                #print([i, int((point_coord[0] + other_btwn_point_coord[0]) / 2),
                                              #int((point_coord[1] + other_btwn_point_coord[1]) / 2)])
                                exact.append([i, int((point_coord[0] + other_btwn_point_coord[0]) / 2),
                                              int((point_coord[1] + other_btwn_point_coord[1]) / 2)])
                                del exact[to_delete_other_btwn]
                                del exact[to_delete]
                                del btwn[btwn_del]
                                deleted_points.extend([point, i, other_btwn_poit])
                    except:
                        try:
                            coord_adj, to_delete_frm = find_instruction(i, point, frm)
                            point_coord, to_delete = find_coordinate(point, exact)
                            if point_coord != (-1, -1):
                                #print([i, coord_adj[0] + point_coord[0], coord_adj[1] + point_coord[1]])
                                exact.append([i, coord_adj[0] + point_coord[0], coord_adj[1] + point_coord[1]])
                                deleted_points.append(point)
                                del exact[to_delete]
                                del frm[to_delete_frm]
                        except:
                            pass
    return exact, frm, btwn, deleted_points


start_time = time.time()
instructions = read_file('input_day7.txt')
g = create_graph(instructions)
g1, g2 = (g.subgraph(c) for c in nx.connected_components(g))
if "SHOVEL" in g1:
    g_adjusted = g1
else:
    g_adjusted = g2

smaller_instructions = []
exact = []
btwn = []
frm = []
nodes = []
for i in g_adjusted:
    for ind, j in enumerate(instructions[3]):
        for k in instructions[4][ind]:
            if i == k:
                exact, btwn, frm, nodes = split_instructions(j, exact, btwn, frm, nodes)

for i in range(0, 20):
    deleted_points = []
    g_d = create_digraph(exact, btwn, frm)
    od, id = find_out_in_degree(g_d)
    for i in od:
        if od[i] == 0 and id[i] == 1:
            exact, frm, btwn, deleted_points = update_point(i, g_d, exact, frm, btwn, od, deleted_points)

print('1st part answer: ' + str(exact))
print("--- %s seconds for 1st part---" % (time.time() - start_time))

# start_time = time.time()
# instructions = read_file('input_day7.txt')
# g = create_graph(instructions)
# g1, g2 = (g.subgraph(c) for c in nx.connected_components(g))
# if "X" in g1:
#     g_adjusted = g1
# else:
#     g_adjusted = g2
#
# smaller_instructions = []
# exact = []
# btwn = []
# frm = []
# nodes = []
# for i in g_adjusted:
#     for ind, j in enumerate(instructions[3]):
#         for k in instructions[4][ind]:
#             if i == k:
#                 exact, btwn, frm, nodes = split_instructions(j, exact, btwn, frm, nodes)
#
# for i in range(0, 20):
#     deleted_points = []
#     g_d = create_digraph(exact, btwn, frm)
#     od, id = find_out_in_degree(g_d)
#     print(od)
#     for i in od:
#         if od[i] == 0:
#             exact, frm, btwn, deleted_points = update_point(i, g_d, exact, frm, btwn, od, deleted_points)
#
# print('2nd part answer: ' + str(exact))
print("--- %s seconds for 2nd part---" % (time.time() - start_time))

# # 2. Draw the graph (with_labels=True is the default here)
# nx.draw_networkx(
#     g_d,
#     node_color="skyblue",
#     node_size=80,
# )
#
# # 3. Display the plot
# plt.axis("off")  # Removes the outer border box
# plt.show()
