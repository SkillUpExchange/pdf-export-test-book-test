def greet(name):
    print("Hello,\n" + name)   # \n must print as backslash-n, once
    path = "C:\\Users\\demo"   # two backslashes each, not four
    note = `raise`             # backticks must not gain a backslash
    return f"{name!r}\t done"
