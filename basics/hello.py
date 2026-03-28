import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())  # Auto-searches parent directories

temprature = 10
if temprature > 30:
    print("It's a hot day")
elif temprature > 20:
    print("It's a nice day")
elif temprature > 10:
    print("It's a bit cold")
else:
    print("It's cold")
