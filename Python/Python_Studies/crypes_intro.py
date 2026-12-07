# a standard-library door into C

# -> it can load compiled C libraries and call their functions
# -> provides C's fixed-size types, which are raw values in memory, not Python objects
# -> can read the bytes at an address

import ctypes

libc = ctypes.CDLL(None)
print(libc.strlen(b"hello"))

# "hello" is a bytes object, which is what C strings look like from Python.

print(list(b"hello"))
print(b"hello".hex(" "))
print(libc.strlen("hello"))
# This returns '1'. Why not 5? Good question.
# with plain bytes b"hello" we're reading something like:
# "68 65 6c 6c 6f 00" so it's reading all the bytes until it reaches 00
# Therefore 5. Without the plain bytes readin, we're actually reading
# utf-32, which is 4 bytes at a time, and therefore we'l stop at the first 00:
# 68 00 00 00 65 00 00 00 6c 00 00 00 ...
# Which gives us a length of 1

for enc in ("utf-8", "utf-16-le", "utf-32-le"):
    print(enc, "hello".encode(enc).hex(" "))

print(libc.strlen("hello".encode()))