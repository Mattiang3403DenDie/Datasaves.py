#use 3.08 or better versions to work

import json as j
import os

dataSaves = "data.json"

def Save(pwd):
    with open(dataSaves, "w") as data:
        j.dump({"password":pwd},data)

def Load():
    if os.path.exists(dataSaves):
        with open(dataSaves, 'r') as f:
            myData = j.load(f)
            return myData.get("password")
    return None

userinp = str(input("Your password"))

if userinp=="request password":
    saved_pswd = Load()
    if saved_pswd:
        print(f'password: {saved_pswd}')
else:
    print(f'password: {userinp}')
    Save(userinp)
