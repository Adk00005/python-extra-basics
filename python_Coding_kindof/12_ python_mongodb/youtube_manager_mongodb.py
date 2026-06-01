from pymongo import MongoClient 
from bson import ObjectId # pymongo always return id in bson format

#client = MongoClient("mongodb+srv://youtubepy:<youtubepy>@cluster0.po60jzk.mongodb.net/ytmanager")
                    # Not a good idea to include id and password in code files.
client = MongoClient("mongodb+srv://chai:chai@cluster0.po60jzk.mongodb.net/"
                     , tlsAllowInvalidCertificates=True)
                     # tlsAllowInvalidCertificates=True - not a good way to handle ssl
                     # pymongo does not provide ssl certificate while it's necessary in mongodb connection
print(client)
db = client["ytmanager"]
video_collection = db["videos"]

# print(video_collection)

def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})

def list_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")
    # mongodb takes id in the form of "_id"
def update_video(video_id, new_name, new_time):
    video_collection.update_one(
        {'_id': ObjectId(video_id)}, # kisko update karna hai
        {"$set": {"name": new_name, "time": new_time}} # kya kya update karna hai wo values bata do
        # "$set" used in mongodb to take new values
    )
def delete_video(video_id):
    video_collection.delete_one({"_id": ObjectId(video_id)})
    # todo: debug this video id problem
def main():
    while True:
        # mongodb doesn't require cursor as it is stable database. only mysql or others databases
        # need it to protect from database crash.

        print("\n youtube Manager App")
        print("1. List all Videos: ")
        print("2. Add A new Videos: ")
        print("3. Update a Videos: ")
        print("4. Delete a videos: ")
        print("5. Exit the app: ")
        choice = input("Enter your choice: ")

        if choice == "1":
            list_videos()
        elif choice == "2":
            name = input("Enter the video name: ") # id - not required as mongodb handles it itself.
            time = input("Enter the video time: ")
            add_video(name, time)  
        elif choice == "3":
            video_id = input("Enter the video id to update: ")
            name = input("Enter the updated video name: ")
            time = input("Enter the updated video time: ")
            update_video(video_id, name, time)  
        elif choice == "4":
            video_id = input("Enter the video id to delete: ")
            delete_video(video_id)
        elif choice == "5":
            break
        else:
            print("Invalid Choice") 
          

            

if __name__ == "__main__":
    main()
