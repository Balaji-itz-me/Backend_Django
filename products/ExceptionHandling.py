
def meth():
    print("a")

    try:
        raise Exception();
    except ZeroDivisionError:
        print('DexE')
        
        try:
            raise FileNotFoundError();
        except FileNotFoundError:
            print("File not found error")
    except Exception as E:
        print("exE")

    finally:
        print("No Zero Division Error")


    print("b")

if __name__ == "__main__":
    meth()

    