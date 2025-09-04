#^ Conditonal
if True:  #! always print
    print("Hello")

age =21
if age>=30:
    print("Old")
elif age>10 and age<30:
    print("Young")
else:
    print("Child")
print("End")



#^ Break & Continue
for val in range(0,10):
    if val==8:
       continue
    elif val==9:
        break

    print(val,end="")



#^ While Loop
count=1  #! variable=Iterator && code inside the loop=Interation
while True:
    print(count)
    count=count+1
    break #! with this run 1 time && without this it run infinite time

nums=[1,2,3,4,5,6,7,8,9,10]
index=0
while index<len(nums):
    if nums[index]%2==0:
        print(nums[index], end=" ") #! print in same line
    index+=1



#^ For Loop   range=(end), [start,end) , [start,end,step)  start/end/step can be negative
nums=[0,1,2,3,4,5,6,7,8,9,10]

for val in nums:
    if val%2==0:
        print(val)

for val in range(len(nums)):
    if val%2==0:
        print(val, end=" ")

for val in range(0,len(nums)):
    if val%2==0:
        print(val, end=" ")

for val in range(0,len(nums),2):
    print(val)



#^ Pass(it is used as a placeholder for future code)--->when loop/function is empty
for val in range(len(nums)):
    pass



#^ ELSE-----> used when we use break in loop
for val in range(0,len(nums),2):
    if val==8:
        print('8 Found')
        break
    print(val,end="")
else:
    print("end")  #! print if loop traverse without break otherwise not print
