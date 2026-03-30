from pymongo import MongoClient

# Connection URI
mongo_uri = "mongodb+srv://sid:8156@sidcluster.fwysycx.mongodb.net/?retryWrites=true&w=majority"
client = MongoClient(mongo_uri)

# Connect to the specific database
db = client['user_data']

# Access the collection
users_collection = db['users']

# Variables to store user data
user_name = "John Doe"
user_email = "john.doe@gmail.com"
user_password = "johnpass"

# Document to be inserted
user_document = {
    "name": user_name,
    "email": user_email,
    "password": user_password
}

# Inserting the document into the collection
insert_result = users_collection.insert_one(user_document)

# Print the ID of the new document
print("Inserted document id:", insert_result.inserted_id)

# Optional: Listing the databases to see if the db was created (if it was not present before)
for db_name in client.list_database_names():
    print(db_name)
