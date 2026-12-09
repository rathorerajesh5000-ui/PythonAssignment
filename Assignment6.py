# Validate the quality and correctness of the email value
# using the following conditions:
#
# Email must not be empty.
# Email must contain @.
# Email must contain . (dot) after @ and @ must appear exactly once.
# Email must end with .com, .org, or .net.
# Email must not be longer than 256 characters.
# Email must start and end with letters and digits.


  #output
  #Enter email: abc@gmail.com
  #Valid Email

email = input("Enter email: ")

email = email.strip()

if email == "":
    print("Email is empty")

elif email.count("@") != 1:
    print("Not valid email")

elif "." not in email.split("@")[1]:
    print("Not valid email")

elif not email.endswith((".com", ".net", ".org")):
    print("Email must end with .com, .net, .org")

elif len(email) > 256:
    print("Email must not be longer than 256 characters")

elif not (email[0].isalnum() and email[-1].isalnum()):
    print("Email must start and end with letters or digits")

else:
    print("Valid Email")