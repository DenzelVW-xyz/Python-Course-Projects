temp1 = input("Enter weather temperature for Monday ")
temp2 = input("Enter weather temperature for Tuesday ")
temp3 = input("Enter weather temperature for Wednesday ")


def avgTemp(t1, t2, t3):
    res = (t1 + t2 + t3) / 3
    return res


print("Average temp is : ", avgTemp(temp1, temp2, temp3))

# This is a TypeError, This happens when you try to do functions on unsupported data types, like dividing a string with a number.
# You can handle this error by writing a try and except block to handle the TypeError


# The following is the corrected version:
def avgTemp_fixed(t1, t2, t3):
    try:
        res = (t1 + t2 + t3) / 3
    except TypeError:
        print("Error, You cannot use arithmetic functions on strings.")
    return res
