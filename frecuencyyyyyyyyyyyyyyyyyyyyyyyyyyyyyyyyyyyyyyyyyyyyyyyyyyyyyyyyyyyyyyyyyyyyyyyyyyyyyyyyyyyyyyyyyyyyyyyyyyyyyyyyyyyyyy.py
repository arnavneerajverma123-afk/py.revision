test_d = {'Codingal':2,'Codingal':2,'is':2,'best':2,'for':2,'Coding':1}
print("original dictionary:"+str(test_d))
K=2
res=0
for key in test_d:
    if test_d[key]==K:
        res+=1
print("Frequency of K is :",int(res))