import schedule
import time
import requests
import json
import datetime
NTFY_TOPIC = "vertex-mess-27308" 
TIMINGS = {
    "Breakfast": "07:00",
    "Lunch": "11:10",
    "Snacks": "16:10",
    "Dinner": "19:00"
}

def load_menu():
    try:
        with open('menu.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: menu.json not found!")
        return None

def send_notification(meal_type):
    menu = load_menu()

    if not menu:
        return
    current_day = datetime.datetime.now().strftime("%A")

    try:
        food_items = menu[current_day][meal_type]
        message = f"{food_items}"
        title = f"{current_day} {meal_type}"
        
        headers = {
            "Title": title,
            "Priority": "4",
            "Tags": "curry"
        }
        
        url = f"https://ntfy.sh/{NTFY_TOPIC}"
        response = requests.post(url, data=message.encode(encoding='utf-8'), headers=headers)
        
        if response.status_code == 200:
            print(f" Notification sent for {current_day} {meal_type}")
        else:
            print(f" Failed to send notification: {response.text}")
            
    except KeyError:
        print(f" Data missing for {current_day} - {meal_type}")

def start_scheduler():
    print(f" MessFood Lol started! Targeting topic: {NTFY_TOPIC}")
    
    schedule.every().day.at(TIMINGS["Breakfast"]).do(send_notification, "Breakfast")
    schedule.every().day.at(TIMINGS["Lunch"]).do(send_notification, "Lunch")
    schedule.every().day.at(TIMINGS["Snacks"]).do(send_notification, "Snacks")
    schedule.every().day.at(TIMINGS["Dinner"]).do(send_notification, "Dinner")

    while True:
        schedule.run_pending()
        time.sleep(30)

if __name__ == "__main__":
    send_notification("Lunch") 
    start_scheduler()