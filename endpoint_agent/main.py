import time
import requests

def send_event(event):
    requests.post("http://127.0.0.1:8000/event", json=event)

def run_agent():
    while True:
        event = {
            "type": "file_access",
            "file": "test.txt",
            "user": "local_user"
        }

        print("[AGENT] Sending event:", event)
        send_event(event)

        time.sleep(5)

if __name__ == "__main__":
    run_agent()
