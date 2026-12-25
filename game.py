import random
def check(comp,user):
    if comp==user:
        return 0
    if comp==0 and user==1:
        return-1
    if comp ==1 and user==2:
        return -1
    if comp ==2 and user ==0:
        return 1
    return 1
comp= random.randint(0,2)
usre =int(input(" o for Rock  \n 1 for cisear \n 2 for paper"))
score=check(comp,usre)
print("you :",usre)
print("computer :",comp)
if(score == 0):
    print("Its a draw")
elif(score== -1):
    print("you loose")
else:
    print("you win")        
    