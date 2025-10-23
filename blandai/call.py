import os
import requests
import json
from blandai.webhook import get_id
from blandai.update_contact import update
def caller(data):
    # print(data)
    url = os.getenv('BLANDAI_BASEURL')+'/batches'

    payload = json.dumps({
    "pathway_id": "a3193841-a70d-4b51-a9d8-72ef1db72e9b",
    "call_data": [
        {
        "phone_number": "+910120124088"
        },
        {
        "phone_number": "+919717759501"
        },
        {
        "phone_number": "+918178487547"
        },
        {
        "phone_number": "+9191930414116"
        }
    ],
    "label": "Test01",
    "test_mode": True,
    "record": True,
    "webhook":os.getenv("SERVER_ADDRESS") +"/webhook",
    "campaign_id": "test01u2opia"
    })
    print(payload)
    print(data)
    headers = {
    'Content-Type': 'application/json',
    'authorization': os.getenv("SERVER_ADDRESS")
    }

    response = requests.request("POST", url, headers=headers, data=data)

    print(response.text)
    
    response_data = response.json()
    try:
        if response_data :
            status = response_data["status"]
            if status=="error":
                phone_number = response_data['call']['phone_number']
                c_id = get_id(phone_number)
                update(str(c_id),"null","null","Wrong Number")
            print("Extracted ID:", id)
        else:
            print("Could not find 'id' in response data.")   
    except:
        pass
    
    

        
        
    return("success")