import sympy as sp
from sympy.parsing.sympy_parser import parse_expr


def read_file(file_name):
    text_file = open(file_name, "r")
    lines = text_file.read().split('\n')
    var_names = []
    equations = []
    for i in lines:
        l = i.split(' ')
        if "at" in i:
            if "x_" + l[0] not in var_names:
                var_names.extend(["x_" + l[0], "y_" + l[0]])
            equations.append("x_" + l[0] + '=' + l[-1].split(',')[0])
            equations.append("y_" + l[0] + '=' + l[-1].split(',')[1])
        elif "from" in i:
            if "x_" + l[0] not in var_names:
                var_names.extend(["x_" + l[0], "y_" + l[0]])
            if "x_" + l[-1] not in var_names:
                var_names.extend(["x_" + l[-1], "y_" + l[-1]])
            equations.append("x_" + l[0] + '=' + str(int(l[2].split(',')[0])) + "+x_" + l[-1])
            equations.append("y_" + l[0] + '=' + str(int(l[2].split(',')[1])) + "+y_" + l[-1])
        else:
            if "x_" + l[0] not in var_names:
                var_names.extend(["x_" + l[0], "y_" + l[0]])
            if "x_" + l[-1] not in var_names:
                var_names.extend(["x_" + l[-1], "y_" + l[-1]])
            if "x_" + l[-3] not in var_names:
                var_names.extend(["x_" + l[-3], "y_" + l[-3]])
            equations.append("2*x_" + l[0] + '=' + "+x_" + l[-1] + "+x_" + l[-3])
            equations.append("2*y_" + l[0] + '=' + "+y_" + l[-1] + "+y_" + l[-3])
    eq = []

    variables = sp.symbols(var_names)
    local_dict = dict(zip(var_names, variables))
    for eq_str in equations:
        lhs_str, rhs_str = eq_str.split("=")
        lhs = parse_expr(lhs_str, local_dict=local_dict)
        rhs = parse_expr(rhs_str, local_dict=local_dict)
        eq.append(sp.Eq(lhs, rhs))
    return eq, variables, var_names


instructions = read_file('input_day7.txt')
solution = sp.linsolve(instructions[0], instructions[1])
for ind, i in enumerate(instructions[2]):
    if i == 'x_SHOVEL' or i == 'y_SHOVEL' or i == 'x_X' or i == 'y_X':
        print(i, list(solution)[0][ind])
