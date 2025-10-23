
import requests
import json
import os

def update(id,summary,recording_url,tag):
    
    tags = {
        "no-answer": "Call not connected",
        "completed": "Call Connected",
        
    }
    
    url = os.getenv("SALESMATE_BASEURL")+"/contact/v4/"+id

    payload = json.dumps({
    "tags": tag,
    "recording": recording_url,
    "summary":summary
    })
    headers = {
    'Content-Type': 'application/json',
    'accessToken': os.getenv("SALESMATE_SECRET_KEY"),
    'x-linkname': 'messagecentral.salesmate.io'
    }

    response = requests.request("PUT", url, headers=headers, data=payload)

    print(response.text)

    return(response.text)