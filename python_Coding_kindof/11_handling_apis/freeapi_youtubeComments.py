import requests

def fetch_random_youtube_comment():
    url = "https://api.freeapi.app/api/v1/public/youtube/comments/cv-6bAeYsOY"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        name = user_data[2]
        top_comment_snippet = name["snippet"]["topLevelComment"]["snippet"]
        username = top_comment_snippet["authorDisplayName"]
        comment = top_comment_snippet["textDisplay"]
        return username, comment
    else:
        raise Exception("Failed to load data")
    
def main():
    try:
        username, comment = fetch_random_youtube_comment()
        print(f"Username: {username} \nComment: {comment}")
    except Exception as e:
        print(str(e))



if __name__ == "__main__":
    main()
