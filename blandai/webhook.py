import requests
import json
from blandai.update_contact import update
import os

def webhook_handle(data):
    print("webhook recieved",data)
    summary = data["summary"]
    recording_url = data["recording_url"] 
    print("call recording ",data["recording_url"])
    print("call summary ",data["summary"])
    tag = data["status"]
    contact_id = get_id(data["to"])
    print("contact_id found",contact_id)
    update(str(contact_id),summary,recording_url,tag)
    return "success"


def get_id(phone_number):

    url = os.getenv("SALESMATE_SECRET_KEY") +"/contact/v4/search"

    payload = json.dumps({
    "displayingFields": [
        "contact.id"
    ],
    "filterQuery": {
        "group": {
        "operator": "AND",
        "rules": [
            {
            "condition": "EQUALS",
            "moduleName": "Contact",
            "field": {
                "fieldName": "contact.mobile",
                "displayName": "Mobile",
                "type": "String"
            },
            "data": phone_number,
            "eventType": "String"
            }
        ]
        }
    },
    "moduleId": 1,
    "reportType": "get_data",
    "getRecordsCount": True
    })
    headers = {
    'Content-Type': 'application/json',
    'accessToken': os.getenv("SALESMATE_SECRET_KEY"),
    'x-linkname': os.getenv("SALESMATE_LINKNAME")
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    print(response.text)
    response_data = response.json()
    if response_data and "Data" in response_data and "data" in response_data["Data"]:
        c_id = response_data["Data"]["data"][0]["id"]
        print("Extracted ID:", c_id)
    else:
        print("Could not find 'id' in response data.")
    return c_id
