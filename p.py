# שימוש ב־PyMongo להדגמת אופרטורים ופקודות מרכזיות במונגו די בי
from pymongo import MongoClient
import re

client = MongoClient("mongodb://localhost:27017/")
db = client["demo_db"]
users = db["users"]

# --- איפוס האוסף ---
users.delete_many({})  # איפוס נתונים ישנים

# --- הוספת מסמכים (insertMany) ---
users.insert_many([
    {"name": "Avi", "age": 30, "city": "Haifa", "roles": ["user"], "salary": 9000, "active": True},
    {"name": "Dana", "age": 23, "city": "Tel Aviv", "roles": ["admin", "user"], "salary": 15000, "active": True},
    {"name": "Maya", "age": 27, "city": "Jerusalem", "roles": ["user", "editor"], "salary": 11000, "active": False},
    {"name": "Gil", "age": 42, "city": "Haifa", "roles": ["user"], "salary": 16000, "active": True},
    {"name": "Tamar", "age": 38, "city": "Eilat", "roles": ["user"], "salary": 8000, "active": False},
    {"name": "Amit", "age": 20, "city": "Tel Aviv", "roles": ["user"], "salary": 7000, "active": True}
])
# פלט: 6 משתמשים הוזנו למסד

# --- הוספת משתמש בודד (insertOne) ---
users.insert_one({"name": "Ron", "age": 35, "city": "Ashdod", "roles": ["editor"], "salary": 10000})
# פלט: נוסף משתמש בשם Ron

# --- עדכון שדה בודד (set) ---
users.update_one({"name": "Ron"}, {"$set": {"active": True}})
# פלט: Ron סומן כפעיל

# --- עדכון קבוצת מסמכים (updateMany + unset) ---
users.update_many({"salary": {"$lt": 9000}}, {"$unset": {"roles": ""}})
# פלט: לכל מי שמשכורתו מתחת ל־9000 הוסר שדה roles

# --- הוספה למערך (push) ---
users.update_one({"name": "Avi"}, {"$push": {"roles": "admin"}})
# פלט: Avi קיבל role נוסף 'admin'

# --- הוספה ייחודית למערך (addToSet) ---
users.update_one({"name": "Amit"}, {"$addToSet": {"roles": "guest"}})
# פלט: Amit קיבל guest אם לא היה לו

# --- הסרה ממערך (pull) ---
users.update_one({"name": "Dana"}, {"$pull": {"roles": "admin"}})
# פלט: Dana לא תופיע יותר עם role 'admin'

# --- הגדלה של ערך מספרי (inc) ---
users.update_one({"name": "Gil"}, {"$inc": {"age": 1}})
# פלט: גיל של Gil עלה ב־1

# --- חיפוש עם or ---
users.find({"$or": [{"city": "Haifa"}, {"salary": {"$gte": 16000}}]})
# פלט: כל מי שמחיפה או עם משכורת 16,000+

# --- חיפוש עם and ---
users.find({"$and": [{"active": True}, {"salary": {"$gt": 10000}}]})
# פלט: פעילים עם משכורת מעל 10,000

# --- חיפוש עם nor ---
users.find({"$nor": [{"city": "Haifa"}, {"age": {"$lt": 25}}]})
# פלט: לא מחיפה וגם לא צעירים מ־25

# --- חיפוש ב־in (רשימת ערכים) ---
users.find({"city": {"$in": ["Tel Aviv", "Jerusalem"]}})
# פלט: תושבי ת"א וירושלים

# --- חיפוש לא ב־in (nin) ---
users.find({"age": {"$nin": [23, 42]}})
# פלט: כל מי שלא בן 23 ולא 42

# --- חיפוש לפי קיום שדה (exists) ---
users.find({"roles": {"$exists": True}})
# פלט: רק מי שיש לו roles

# --- חיפוש לפי not ---
users.find({"age": {"$not": {"$lt": 30}}})
# פלט: גיל 30 ומעלה

# --- חיפוש עם גדול מ (gt), קטן מ (lt), שווה (eq), שונה (ne) ---
users.find({"salary": {"$gt": 10000}})
# פלט: שכר מעל 10,000

users.find({"age": {"$lt": 30}})
# פלט: גיל מתחת ל־30

users.find({"city": {"$eq": "Haifa"}})
# פלט: כל מי שגר בחיפה

users.find({"active": {"$ne": True}})
# פלט: לא פעילים

# --- חיפוש עם regex (כמחרוזת) ---
users.find({"name": {"$regex": "^A"}})
# פלט: שמות שמתחילים ב־A

# --- חיפוש עם regex (עם flags) ---
users.find({"name": {"$regex": "a$", "$options": "i"}})
# פלט: שמות שמסתיימים ב־a (לא רגיש לאותיות קטנות/גדולות)

# --- חיפוש עם regex של פייתון (re) ---
users.find({"city": re.compile("^T", re.IGNORECASE)})
# פלט: ערים שמתחילות ב־T (או t)

# --- שליפת ערכים ייחודיים (distinct) ---
users.distinct("city")
# פלט: רשימת ערים בלי כפילות

# --- ספירת מסמכים (count_documents) ---
users.count_documents({"active": True})
# פלט: כמה משתמשים פעילים

# --- בדיקת גודל מערך (size) ---
users.find({"roles": {"$size": 2}})
# פלט: משתמשים עם שני roles בדיוק

# --- בדיקת סוג שדה (type) ---
users.find({"salary": {"$type": "int"}})
# פלט: שדות salary שהם מסוג מספר שלם

# --- יצירת אינדקס (createIndex) ---
users.create_index([("city", 1)])
# פלט: נוצר אינדקס על city

# --- מיון (sort) ומגבלה (limit, skip) ---
users.find().sort("age", -1).limit(3)
# פלט: שלושה המבוגרים ביותר

users.find().sort("salary", 1).skip(2).limit(2)
# פלט: בעלי שכר השלישי והרביעי הכי נמוך

# --- מחיקת מסמך (deleteOne) ---
users.delete_one({"name": "Tamar"})
# פלט: Tamar נמחקה

# --- מחיקת קבוצה (deleteMany) ---
users.delete_many({"active": False})
# פלט: כל הלא פעילים נמחקו

# --- Aggregation Pipeline – Group By עם סכימה (sum) ---
users.aggregate([
    {"$group": {"_id": "$city", "total_salary": {"$sum": "$salary"}}}
])
# פלט: סכום משכורות לכל עיר

# --- Aggregation – Group By ממוצע (avg) ---
users.aggregate([
    {"$group": {"_id": "$city", "avg_age": {"$avg": "$age"}}}
])
# פלט: ממוצע גיל לכל עיר

# --- Aggregation – Group By עם min/max ---
users.aggregate([
    {"$group": {"_id": "$city", "min_age": {"$min": "$age"}, "max_age": {"$max": "$age"}}}
])
# פלט: גיל מינימום ומקסימום לכל עיר

# --- Aggregation – Group By וספירה (count) ---
users.aggregate([
    {"$group": {"_id": "$active", "count": {"$sum": 1}}}
])
# פלט: כמה פעילים/לא פעילים

# --- Aggregation – Match, Project, AddFields ---
users.aggregate([
    {"$match": {"salary": {"$gte": 10000}}},
    {"$project": {"name": 1, "salary": 1, "_id": 0}},
    {"$addFields": {"salaryInDollar": {"$divide": ["$salary", 3.5]}}}
])
# פלט: שמות, שכר, שכר בדולרים

# --- Aggregation – sort, limit ---
users.aggregate([
    {"$sort": {"salary": -1}},
    {"$limit": 2}
])
# פלט: שני בעלי השכר הגבוה ביותר

# --- Aggregation – $lookup (Join) ---
# נניח שיש אוסף נוסף db["departments"]
departments = db["departments"]
departments.delete_many({})
departments.insert_many([
    {"dept_id": 1, "name": "HR"},
    {"dept_id": 2, "name": "Engineering"},
    {"dept_id": 3, "name": "IT"}
])
users.update_many({}, {"$set": {"dept_id": 2}})
users.update_one({"name": "Avi"}, {"$set": {"dept_id": 1}})
users.aggregate([
    {"$lookup": {
        "from": "departments",
        "localField": "dept_id",
        "foreignField": "dept_id",
        "as": "dept_info"
    }}
])
# פלט: כל משתמש עם מידע מחובר על המחלקה שלו

# --- Aggregation – replaceRoot ---
users.aggregate([
    {"$replaceRoot": {"newRoot": "$$ROOT"}}
])
# פלט: לא משנה את מבנה המסמך (לרוב בשימוש אחרי $lookup)

# --- איפוס לסיום ---
users.delete_many({})
departments.delete_many({})
# פלט: כל הנתונים נמחקו

