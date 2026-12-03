

#Algorithm
'''
1.Take input a number from user.
2.check is number armstrong Yes or No.
3.show oput. if yes.. True else: False
'''
class Solution:
    def armstrong_number(self,x :int):
        New = x
        if x < 0:
            print("This is not Armstrong number.")
            return
        Number_of_digit = len(str(New))
        sums = 0

        while New != 0:
            last_digit = New % 10
            sums = last_digit ** Number_of_digit + sums
            New = New // 10
        if sums == x:
            print("Yes",sums,"is Armstrong Numbers.")
        else:
            print("This is not Armstrong numbers.")

user_input = int(input("Enter your numbers :"))
sl = Solution()
if __name__ == "__main__":


    sl.armstrong_number(user_input)


