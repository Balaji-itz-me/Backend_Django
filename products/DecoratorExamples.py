
def my_decorators(func):
    def wrapper(*args,**kwargs):
        print("Hello")
        func(*args,**kwargs)
        print("How are you")

    return wrapper

def my_decor_2(func):
    def abc(*args,**kwargs):
        print("Hello finally")
        func(*args,**kwargs)
        print("How are you after long time")
    return abc


@my_decor_2
@my_decorators
def greet(name):
    print(name)


@my_decorators
def say_hello(name):
    print(name)


if __name__=="__main__":
    greet("Powthira")
    