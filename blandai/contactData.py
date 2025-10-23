
import requests
import json
from datetime import datetime, timedelta
import os

from blandai.getTimeZone import TimeZone


# def get_contacts():
#     contacts_fd = get_contacts_for(1)
#     contacts_sd = get_contacts_for(2)
#     contacts_td = get_contacts_for(3)
#     data = schedule_cron(contacts_od,contacts_td)
#     return data
#     return({"oneday":contacts_od,"threeday": contacts_td})


def get_contacts_for(delta):
    print("getting contacts")
    url = os.getenv("SALESMATE_BASEURL")+"/contact/v4/search"
    date = getDate(delta+1)
    endDate = getDate(delta)
    
    print("is after,--",date)
    print("is before,--",endDate)
    # return(date)

    payload = json.dumps(
        {
            "displayingFields": [
                "contact.email",
                "contact.mobile",
                "contact.id",
                "contact.billingCountry",
                "contact.billingCity",
            ],
            "filterQuery": {
                "group": {
                    "operator": "AND",
                    "rules": [
                        {
                            "condition": "IS_AFTER",
                            "moduleName": "Contact",
                            "field": {
                                "fieldName": "contact.createdAt",
                                "displayName": "Created At",
                                "type": "DateTime",
                            },
                            "data": date,
                            "eventType": "DateTime",
                        },
                        {
                            "condition": "IS_BEFORE",
                            "moduleName": "Contact",
                            "field": {
                                "fieldName": "contact.createdAt",
                                "displayName": "Created At",
                                "type": "DateTime",
                            },
                            "data": endDate,
                            "eventType": "DateTime",
                        },
                        {
                            "condition": "NOT_EQUALS",
                            "moduleName": "Contact",
                            "field": {
                                "fieldName": "contact.billingCountry",
                                "type": "String",
                            },
                            "data": "India",
                            "eventType": "String",
                        },
                        {
                            "condition": "NOT_EQUALS",
                            "moduleName": "Contact",
                            "field": {
                                "fieldName": "contact.tags",
                                "type": "Tag",
                            },
                            "data": "Call Connected",
                            "eventType": "String",
                        },
                        {
                            "condition": "NOT_EQUALS",
                            "moduleName": "Contact",
                            "field": {
                                "fieldName": "contact.tags",
                                "type": "Tag",
                            },
                            "data": "Wrong Number",
                            "eventType": "String",
                        },
                    ],
                }
            },
            "moduleId": 1,
            "reportType": "get_data",
            "getRecordsCount": True,
        }
    )
    headers = {
        "Content-Type": "application/json",
        "accessToken": os.getenv("SALESMATE_SECRET_KEY"),
        "x-linkname": os.getenv("SALESMATE_LINKNAME"),
    }
    
    # print("payloadheaders",payload,headers)

    response = requests.request("POST", url, headers=headers, data=payload)

    
    return filter_contacts(response.text)

def get_time_zones_for_countries():
    # Dictionary to store time zones and corresponding countries
    time_zones = {}

    # Loop through all time zones in pytz

    return time_zones



def filter_contacts(data):
    raw = json.loads(data)["Data"]
    contacts = raw["data"]
    print(contacts)
    contacts_list = {}

    for contact in contacts:
        if contact["mobile"] == "":
            continue
        billing_country = contact["billingCountry"]
        if TimeZone(billing_country) not in contacts_list:
            contacts_list[TimeZone(billing_country)] = [contact]
        else:
            contacts_list[TimeZone(billing_country)].append(contact)
    

    return contacts_list
    # print("Filtering contacts",json.dumps(data))


def getDate(delta):
    time = datetime.now() - timedelta(days=delta)
    # date = "Jul 25, 2024 05:30 AM"
    monthName = {
        1: "Jan",
        2: "Feb",
        3: "Mar",
        4: "Apr",
        5: "May",
        6: "Jun",
        7: "Jul",
        8: "Aug",
        9: "Sep",
        10: "Oct",
        11: "Nov",
        12: "Dec",
    }
    month = monthName[time.month]
    newdate = (
        str(month)
        + " "
        + str(time.day)
        + ", "
        + str(time.year)
        + " "
        + str(time.time())
    )

    return newdate



def make_call(contacts,time):
    url = "https://api.bland.ai/v1/calls"

    payload = {
        "call_data": "+918527716732",
        "pathway_id": "a3193841-a70d-4b51-a9d8-72ef1db72e9b",
    }
    headers = {
        "authorization": "sk-9xdcp2dh9z8p6yb588kbkm2dt80kp9jlpvrr46bjmpkyn7cin9r4wx9o8oe93hqy69",
        "Content-Type": "application/json",
    }

    response = requests.request("POST", url, json=payload, headers=headers)

    print(response.text)
