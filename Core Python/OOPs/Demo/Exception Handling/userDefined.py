class MyException(Exception):
# class MyException(ValueError):
    def __init__(self, *args):
        self.msg = args
