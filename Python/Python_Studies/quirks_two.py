import dis

for n in (-6, -5, 256, 257):
    print(n, int(str(n)) is int(str(n)))


# compiler output:
code = compile('print(len("x" * 3 * 2 * 4 * 2) is int("48"))', "<t>", "exec")
print(code.co_consts)
print(code.co_names)

dis.dis('x = 257\ny = int("257")\nprint(x is y)')
# co_consts: (257, '257', None)
# co_names:  ('x', 'int', 'y', 'print')