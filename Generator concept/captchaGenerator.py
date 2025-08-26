#generating captcha
from random import *
import time
def captcha_generator():
    alphanumeric='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    while True:
        captch=''
        for i in range(6):
            captch+=choice(alphanumeric)
        yield captch


captcha=captcha_generator()

for i in captcha:   #infinite loop
    print(i)
