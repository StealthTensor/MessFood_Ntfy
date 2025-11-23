# MessFood_Ntfy

A Python-based automated notification system that sends daily mess menu updates to your devices using [ntfy.sh](https://ntfy.sh).

##  Features

- **Automated Scheduling**: Sends notifications automatically at breakfast, lunch, snacks, and dinner times.
- **Daily Menu**: Reads from a `menu.json` file to send the correct menu for the current day.
- **Push Notifications**: Uses `ntfy.sh` for easy, app-free push notifications on Android/iOS/Desktop.
- **Docker Support**: Includes a Dockerfile for easy containerized deployment.

![Sample Notification](sample.jpg)

##  Prerequisites

- Python 3.9+
- Internet connection (for sending requests to ntfy.sh)

##  Installation & Usage

### Local Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/StealthTensor/MessFood_Ntfy
    cd MessFood_Ntfy
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    python app.py
    ```
    The script will send an immediate "Lunch" notification as a test and then start the scheduler.

### Docker Setup

1.  **Build the image**:
    ```bash
    docker build -t messfood-ntfy .
    ```

2.  **Run the container**:
    ```bash
    docker run -d --name mess-notifier messfood-ntfy
    ```

##  Configuration

### Changing the Menu
Edit the `menu.json` file to update the food items for each day and meal type. The structure is:
```json
{
  "Day": {
    "Breakfast": "...",
    "Lunch": "...",
    "Snacks": "...",
    "Dinner": "..."
  }
}
```

### Changing the Notification Topic
In `app.py`, change the `NTFY_TOPIC` variable to your desired ntfy topic:
```python
NTFY_TOPIC = "your-custom-topic-name"
```
You can then subscribe to this topic on the ntfy app or website.

### Adjusting Timings
Modify the `TIMINGS` dictionary in `app.py` to change when notifications are sent:
```python
TIMINGS = {
    "Breakfast": "07:00",
    "Lunch": "11:10",
    "Snacks": "16:10",
    "Dinner": "19:00"
}
```

## Contributing

Feel free to fork this repository and submit pull requests.
