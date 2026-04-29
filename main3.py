#the average of 40 number is 38. Later on it was detected that 56 was misread as 36. Find the correct average.
average=38
total=40
sum=average*total
wrongnum=36
rightnum=56
newsum=sum-wrongnum+rightnum
newaverage=newsum/40
print(f"The new average {newaverage}")