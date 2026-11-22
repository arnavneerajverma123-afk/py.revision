def cube(no):
    return no**3
def by_three(no):
    if no % 3 == 0:
        return cube(no)
    else:
        return False
print(by_three(9))
print(by_three(4))