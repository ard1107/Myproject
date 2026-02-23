a=[1,1,0,1,1,1,0,1,0,0]
temp=0
for i  in a:
    if i==1:
        temp+=1

if temp>=7:
    print('elligible for exam')

else:
    print("not eligible for exam ")