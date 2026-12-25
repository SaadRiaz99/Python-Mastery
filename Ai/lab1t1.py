import numpy as np

data = {
    "Owner" :{
    "name" : "Saad Bin Riaz",
    "Age" : 19,
    "Favorite _ Subject" : "Python"
    },
    "Employee" :{
        "name" : "Saad",
        "Age" : 19,
        "Favorite _ Subject" : "Python_Ai"
        },
}
# data["Owner"]["name"] = "Saad Bin Riaz"
print(data["Owner"]["name"], data["Owner"]["Age"])
print(data["Employee"]["name"], data["Employee"]["Age"])
