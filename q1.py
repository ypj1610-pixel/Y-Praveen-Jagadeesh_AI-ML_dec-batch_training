username = input()
a = int(1)
while(a == 1):
  if(len(username)<5):
    print("Invalid username. username should contain atleast 5 characters.")
    break
  if(username.count(" ") == len(username)):
    print("Invalid username. username must not contain only spaces.")
    break
  if(username.lower() == "admin"):
    print("Invalid username. username must not be admin ignoring the lower and uppercase difference.")
    break
  a = 0
if(a == 0):
  print("Valid username")
