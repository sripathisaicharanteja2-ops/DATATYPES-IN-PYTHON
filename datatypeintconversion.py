Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype
>>> int(6)
6
>>> int(8.9)
8
>>> int(8+6j)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int(8+6j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int("sai charn")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("sai charn")
ValueError: invalid literal for int() with base 10: 'sai charn'
>>> int(True)
1
>>> int(False)
0
