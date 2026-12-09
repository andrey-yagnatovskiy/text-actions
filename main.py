from datetime import datetime

from fastapi import FastAPI

app = FastAPI()


@app.get("/time")
def get_server_time():
    now = datetime.now().astimezone()
    timezone = now.tzname() or str(now.tzinfo)
    return {"time": now.isoformat(), "timezone": timezone}

print("Server is running on port 8000")
