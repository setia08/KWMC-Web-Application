import os
import twilio
import twilio.rest
from django.conf import settings
from twilio.rest import Client
import random

class MessaHandler:
    phone_number=None
    otp=None

    def _init_(self,phone_number,otp)-> None:
        self.phone_number=phone_number
        self.otp=otp
    
    def send_otp_on_phone(self):
        client = Client(settings.ACCOUNT_SID,settings.AUTH_TOKEN)

        message = client.messages.create(
                            body="Your Otp is {self.otp}",
                            from_='+918447365796',
                            to='+15558675310'
                        )

print(message.sid)
