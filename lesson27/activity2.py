class employee():
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("empployee deleted")
def create_obj():
    print("making an object")
    obj=employee()
    print("funtion end")
    return obj
print("calling create_obj funtion")
obj=create_obj()
print("program ends ")