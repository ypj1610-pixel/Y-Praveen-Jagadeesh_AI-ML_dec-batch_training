marks = [98,87,37,24,65]
markstuple = tuple(marks)

print("List -> ", marks)
print("data type: " , type(marks))

print("tuple -> ", markstuple)
print("datatype: " , type(markstuple))

print("highest marks : ", max(marks))
print("lowest marks : ", min(marks))

count = (marks[0] >= 40)+(marks[1] >= 40)+(marks[2] >= 40)+(marks[3] >= 40)+(marks[4] >= 40)
print(count, "students scored atleast 40 marks")

validmarkscount = (0 <= marks[0] <= 100) +  (0 <= marks[1] <= 100) +  (0 <= marks[2] <= 100) +  (0 <= marks[3] <= 100) +  (0 <= marks[4] <= 100) 
print("Are all the marks are valid: ", bool(validmarkscount))

marks[2] = 77
print("modified list: ", marks)

  #markstuple[1] = 77.. this results in typeerror
  #Observation: Lists are mutable but tuples are immutable.. hence the "marks" is modified but "markstuple" didnt. 
