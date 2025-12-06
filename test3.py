import random
import string
random_mail = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(6))
print(random_mail)