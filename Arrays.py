import array as arr
array_num = arr.array('i' , [1,2,3,5,3,7,9,3])
print("Original array : " +str(array_num))
print("Number Of Occurrences Of The Number 3 In The Said Array : " +str(array_num.count(3)))
array_num.reverse()
print("Reverse The Order Of The Items : ")
print(str(array_num))