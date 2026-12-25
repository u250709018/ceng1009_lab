# def divide(a,b):
#     try:
#         print("program is starting")
#         result = a/b
#         print("The resul is ",result)
#     except ZeroDivisionError:
#         print("You can not make zero division!")
#     print("program is finished")
#
# divide(10, 4)
# divide(5, 0)

#
# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n, "is not a positive integer")
#         except ValueError:
#             print(n, "is not a positive integer, try again")
#
#
# number = readposint()
#
# print("The number you entered:", number)

#
# def calculate(text):
#     parts = text.split()
#     if len(parts)!= 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == '+':
#             return a + b
#         elif op == '-':
#             return a - b
#         elif op == '*':
#             return a * b
#         elif op == '/':
#             return a / b
#         else:
#             return "Unknown operator"
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return ("You can not divide by zero")
#     return result
#
# while True:
#     text = input("Operation (To quit press q)")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("Result is ", result)
#     finally:
#         print("The process is done")
#
#
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7 )

