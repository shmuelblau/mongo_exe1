import pymongo

myclient = pymongo.MongoClient("mongodb://shmuel:1234@localhost:27017/")

mydb = myclient["mydatabase"]
mycol = mydb["customers"]

mydict = { "name": "John", "address": "Highway 37" }
x = mycol.find_one({"name":"John"})
print(x)

f ={"hhh":"hhh1" , "lll":"lll1"}
f.pop(("hhh"))