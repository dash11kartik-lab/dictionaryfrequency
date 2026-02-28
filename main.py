test_dict={"val1":2, "val2":2, "val3": 2, "its":2, "val4": 1}
print("The origianl dictionary:" + str(test_dict))
K=2

res=0
for key in test_dict:
    if test_dict[key]==K:
        res=res+1

print("The number of times 2 appears is " + str(res))