sub=["AI","Network","Web programming","DAA","DTI"]
mark_AI=int(input("Enter your AI mark:"))
mark_Network=int(input("Enter your Network mark:"))
mark_Webprogramming=int(input("Enter your web programming mark:"))
mark_DAA=int(input("Enter your DAA mark:"))
mark_DTI=int(input("Enter your DTI mark:"))
total = (mark_AI + mark_Network + mark_Webprogramming + mark_DAA + mark_DTI) / 5
print("average=",total) 
if mark_AI <35 or mark_Network <35 or mark_Webprogramming <35 or mark_DAA <35 or mark_DTI <35:
    print("failed in sub")
else:
    if total>=75:
        print("Distinction")
    elif total>=60:
        print("first class")
    elif total>=50:
        print("second class")
    elif total>=35:
        print("pass")
    else:
        print("fail")