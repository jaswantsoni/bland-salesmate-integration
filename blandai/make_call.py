from time import sleep
from blandai.contactData import get_contacts_for
from blandai.schedule import schedule_task
import csv


payloads=[]
def schedule_cron():
  
    hrs=[9,12,15]
    # make ond day contact first
    # use loop for differentiating on the basis of timeZone\
    map_con = []
    for i in range(3):
        contacts = get_contacts_for(i+1)
        print("contactslist",contacts)
        for timezone in contacts:
            print("timezonedata",timezone)
            contact_list =[]
            for contact in contacts[timezone]:
                print(contact["email"])
                contact_list.append(contact["mobile"])
                
            for j in range(3):
                # sleep(10)
                if(i == 0):
                    map_con.append({contact["mobile"]:contact["id"]})
                    payloads.append(schedule_task(timezone,hrs[j],contact_list))
                elif(i==1):
                    j=1
                    map_con.append({contact["mobile"]:contact["id"]})
                    payloads.append(schedule_task(timezone,hrs[j],contact_list))
                    break
                elif(i==2 and j == 1):
                    pass
                else:
                    map_con.append({'contact':contact["mobile"],'id':contact["id"]})
                    payloads.append(schedule_task(timezone,hrs[j],contact_list))
            break   
            # for i in range(3):
    print("map_con",map_con)
    
    
    return payloads
   