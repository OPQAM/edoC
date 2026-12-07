# This program uses exec to accept user code execution.
# It doesn't use eval because eval can only use 1 line at a time.
# Also, we use a loop so as not to forcefully exit.
# input will end upon receiving an Enter.

print("Let's code.\nGo!\n")


lines = []
while True:
    line = input("... ")
    if line == "":
        break
    lines.append(line)

exec("\n".join(lines))