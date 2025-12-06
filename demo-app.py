import uiautomator2 as uc
import time
import json
import requests
import re
import random

def scrollToText():
    device = uc.connect("")
    text = "Feb"
    isNotFindOut = True
    randomSwipeDayCount = random.randint(1,10)
    for i in range(0, randomSwipeDayCount):
        device.swipe(628, 817, 628, 1062)
        time.sleep(0.5)