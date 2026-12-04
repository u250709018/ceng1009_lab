# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1,2,3,4,5]
# b = [4,5,6,7,8,9]
# print_common_elements(a,b)
#
# def check_palindrome(s):
#     reversed_list = []
#     for elem in s:
#         reversed_list.insert(0, elem)
#     if s == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1,2,3,2,1]
# b = [4,5,6]
#
# check_palindrome(a)
# check_palindrome(b)


# def second_largest(lst):
#     first_max = max(lst)
#     second_max = None
#     for element in lst:
#         if element != first_max:
#             if second_max == None or element > second_max:
#                 second_max = element
#
#     return second_max
# a = [10,5,9,1,0,3]
# print(second_largest(a))


# def filter_range(lst):
#     result = []
#
#     for number in lst:
#         if number >= 10 and number <= 50:
#             result.append(number)
#
#     return result
# print(filter_range([18,27,33,27,50,6,7,8,69]))

#

#
# def interleaveStrings(str1, str2):
#     result = ""
#     for i in range (len(str1)):
#         result += str1[i] + str2[i]
#     return result
# print(interleaveStrings("abc", "def"))







