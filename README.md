# MessFood_Ntfy

A small Python script that sends the college mess menu to your phone through [ntfy.sh](https://ntfy.sh), a free push notification service.

<p align="center"><img src="sample.jpg" width="640" alt="Phone notification titled Sunday Lunch listing the dishes"></p>

## What it does

- Reads the menu for each day and meal from [`menu.json`](menu.json).
- Sends it at 07:00, 11:10, 16:10 and 19:00 (set in `TIMINGS` in [`app.py`](app.py)).
- Sends the lunch menu once as soon as it starts, whatever the time.

## Run it

Change `NTFY_TOPIC` in `app.py` to your own topic name, subscribe to it in the ntfy app, then:

```bash
pip install -r requirements.txt
python app.py
```

With Docker (not tested here):

```bash
docker build -f DockerFile -t messfood-ntfy .
docker run -d messfood-ntfy
```

## Limits

- ntfy.sh topics are open: anyone who knows the name can read it or post to it.
- Times follow the machine's clock. A container is usually on UTC.
- The menu is fixed in the file and does not update itself.
