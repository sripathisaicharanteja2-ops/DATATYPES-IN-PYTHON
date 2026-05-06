Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype conversion
>>> #float
>>> float(8)
8.0
>>> float(6.7)
6.7
>>> float(6+3j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    float(6+3j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float("I love you")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    float("I love you")
ValueError: could not convert string to float: 'I love you'
>>> float(True)
1.0
>>> float(False)
0.0
