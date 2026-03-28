
import requests

# # Download a web page
# response = requests.get("https://api.github.com")
# print(response.status_code)  # Should print 200

# print("Hello World!");
# print("Welcome to Python programming.");

name = "Gaurav"
string = f"My name is {name}"
print(string)  # Should print "My name is gaurav"

message = "I  am learning Python using Python programming language."
print(message.count("Python"))  # Should print 2
print(message.replace("Python", "Java"))  # Should replace "Python" with "Java"
print(message.find("Python"))  # Should print the index of the first occurrence of "Python"