Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #slicing
>>> a="codegnan"
>>> a=[0:3]
SyntaxError: invalid syntax
>>> a[0:3]
'cod'
>>> a[0:4]
'code'
>>> a[0]
'c'
>>> a[:4]
'code'
>>> a[:]
'codegnan'
>>> a[4:]
'gnan'
>>> a="codegnan it solutions"
>>> a[-9:]
'solutions'
>>> a[-12:-20]
''
>>> a[4:]
'gnan it solutions'
>>> a[:]
'codegnan it solutions'
>>> a[:7]
'codegna'
>>> a[:8]
'codegnan'
>>> a="machine learning"
>>> a[2:14:2]
'cielan'
>>> [3:13:4]
SyntaxError: invalid syntax
>>> a[3:13:4]
'h r'
>>> a="python course"
>>> a[-1:-9:-2]
'ero '
>>> a[-3:-12:-4]
'r t'
