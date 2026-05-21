import time
from nad import NAD
from config import nad_status

def get_status_blocking(timeout=30, interval=1):

    def get_status():

        return {k: NAD(v).result for k, v in nad_status}

    start = time.time()

    while True:

        status = get_status()
        
        if all(v != "unknown" for v in status.values()):
            return status
        
        if time.time() - start > timeout:
            return status
        
        time.sleep(interval)

rename = {
    'button': {
        'Power': {
            'On': 'Power Off',
            'Off': 'Power On',
        },
        'Mute': {
            'On': 'Unmute',
            'Off': 'Mute',
        }
    }
}
