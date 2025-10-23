from time import sleep
import requests
import json
import os
from datetime import datetime, timedelta


def schedule_task(timezone, hrs, contacts):

    # print(contacts)
    weekday = 0

    today = datetime.now()
    if today.weekday() != 6:
        weekday = today.weekday() + 1
    print("contacts", contacts)

    converted_numbers = [{"phone_number": num} for num in contacts]

    print(converted_numbers)

    extended_payload = json.dumps(
        {
            "pathway_id": "a3193841-a70d-4b51-a9d8-72ef1db72e9b",
            "call_data": converted_numbers,
            "label": "Test01",
            "test_mode": True,
            "campaign_id": "test01u2opia",
        }
    )

    headers = {"Content-Type": "application/json"}

    print(extended_payload)
    
    sleep(11)
    
    url = "https://api.cron-job.org/jobs"
    header = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.getenv("CRON_TOKEN"),
    }
    payload = json.dumps(
        {
            "job": {
                "url": os.getenv("SERVER_ADDRESS")+"/make-call",
                "requestMethod": 1,
                "enabled": "true",
                "saveResponses": True,
                "schedule": {
                    "timezone": timezone,
                    "expiresAt": 0,
                    "minutes": [15],
                    "hours": [16],
                    "mdays": [today.day],
                    "months": [today.month],
                    "wdays": [1,2,3,4,5],
                },
                "extendedData": {"body": extended_payload, "headers": headers},
            }
        }
    )
    request = requests.put(url=url, headers=header, data=payload)
    print(payload)
    print(request.text)
    sleep(3)
    # return payload

    return {"payload": payload, "response": request.text}
