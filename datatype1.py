Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=5
>>> type(a) #int
<class 'int'>
>>> b=8.9
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d="code gnan"
>>> type(d)
<class 'str'>
>>> e='''python'''
>>> type(e)
<class 'str'>
>>> e=4+9j
>>> type(e)
<class 'complex'>
>>> f=2j+6
>>> print(f)
(6+2j)
>>> type(f)
<class 'complex'>
>>> x=5j
>>> print(x)
5j
>>> x=7+9i #syntax errror will come
SyntaxError: invalid decimal literal
>>> y=True
>>> print(y)
True
\
>>> type(y)
<class 'bool'>
>>> z=False
>>> type(z)
<class 'bool'>
>>> x="true"
>>> type(x)
<class 'str'>
>>> print(type(a))
<class 'int'>
