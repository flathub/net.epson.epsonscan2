#!/usr/bin/python

#
# Patch the binary in place: it want to dlopen stuff in /usr
#
# The strings are looked up instead of patched at fixed offsets, which change
# with every plugin release.

PATHS = [b'/usr/share/epsonscan2/', b'/usr/lib/x86_64-linux-gnu/epsonscan2/']

with open('/app/lib/x86_64-linux-gnu/epsonscan2/non-free-exec/es2intif', 'r+b') as exe:
    data = exe.read()
    for path in PATHS:
        if data.count(path + b'\0') != 1:
            raise Exception("expected exactly one {} in es2intif, found {}".format(path, data.count(path + b'\0')))
        exe.seek(data.index(path + b'\0') + 1)
        exe.write(b'app')
