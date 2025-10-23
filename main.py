import json
from typing import Union
from blandai.call import caller

# from blandai.contactData import get_contacts
# from blandai.make_call import make_phone_call
# from blandai.schedule import schedule_task
from fastapi import FastAPI
from dotenv import load_dotenv
import logging as logger
from pydantic import BaseModel
from blandai.make_call import schedule_cron

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from blandai.webhook import webhook_handle

load_dotenv()
logger.basicConfig(
    level=logger.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s"
)


app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/make-call")
def make_call(data: dict):
    print(data)
    keys = data.keys()
    key = list(data.keys())[0]
    return caller(key)



@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    logger.info("read_item")
    logger.warn("read_item")
    logger.error("read_item")
    logger.debug("read_item")
    return {"item_id": item_id, "q": q}


# @app.get("/schedule")
# def read_schedule(data,time, timeZone):
#     return create_job(data,time,timeZone)


@app.get("/schedule")
def schedule():
    return schedule_cron()

@app.post("/webhook")
def webhook(data:dict):
    # key = list(data.keys())[0]
    # print("webhook data",key)
    # print(data)
    return webhook_handle(data)
    