import sys

Value = input("Enter Somthing :")

print("Value :",Value)
print("DataType :",type(Value))
print("Address :",id(Value))
print("Address  Hex :",hex(id(Value)))
print("Size   :",sys.getsizeof(Value), "bytes")