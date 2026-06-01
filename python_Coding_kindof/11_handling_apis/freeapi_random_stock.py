import requests 

def fetch_random_stock():
    url = "https://api.freeapi.app/api/v1/public/stocks/stock/random"
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        username = user_data["Name"]
        current_price = user_data["CurrentPrice"]
        book_value = user_data['BookValue']
        return username, current_price, book_value 
    else:
        raise Exception("Failed!!")
    
def main():
    try:
        username, current_price, book_value = fetch_random_stock()
        print(f"Username: {username} \nCurrent Price: {current_price} \nBook Value: {book_value}")
    except Exception as e:
        print(str(e))


if __name__ == "__main__":
        main()