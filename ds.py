nums=[4,5,6,7,8]#array of numbers

print(nums)

nums[0]=400
print(nums)
print (nums[-1])

print(nums[2:])

nums.append(9)#add number in last
print(nums)
nums.pop()#removes the last number
print(nums)

#Tuples
#movies = (
 #   "interstellar",
  #  "the prestige",
   # "eternal of the spotless mind",
    #"memento",
#)
#movies[0],movies[-1] = movies[-1],movies[0]
#print(movies)

#set
movies ={
    "interstellar",
    "interstellar",
    "the prestige",
    "eternal of the spotless mind",
    "memento",
}
movies.add("spider man")
print(movies)
