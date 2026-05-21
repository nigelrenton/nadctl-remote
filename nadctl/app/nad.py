import requests
from config import nad_uri, nad_port, fade_steps
import time

class NAD:

    def __init__(self, command):

        self.uri = f'{nad_uri}:{nad_port}'
        self.command = command
        self.result = self.process()
    
    def get(self, command):

        params = {'command': command}
        request = requests.get(self.uri, params=params)
        return request.text
    
    def post(self, command):

        json = {'command': command}
        request = requests.post(self.uri, json=json)
        return request.text

    def get_volume_float(self):

        volume = self.get('Main.Volume?')
            
        try:
            n = float(volume.split('=')[1])
            return n
        except ValueError:
            return None

    def volume_stepper(self, s:int, x:float, y:float):

        steps = []
        z = (y - x) / s

        for i in range(1, s + 1):

            n = x + z * i
            if i == s:
                n = y 

            steps.append(round(n * 2) / 2)
        
        return steps

    def process(self):

        r = None
        c, v = self.command.split('_')

        match c:

            case 'status':
            
                match v:
                    
                    case 'power':
                        x = 'Power'
            
                    case 'volume':
                        x = 'Volume'

                    case 'source':
                        x = 'Source'
                    
                    case 'basseq':
                        x = 'EQ'
                    
                    case 'mute':
                        x = 'Mute'

                    case _:
                        x = None
   
                response = self.get(f'Main.{x}?')
                r = response.split('=')[1] if '=' in response else 'unknown'


            case 'power':
            
                match v:
            
                    case 'toggle':

                        status = self.get('Main.Power?').split('=')[1]
                        toggle = 'On' if status == 'Off' else 'Off'
                        r = self.post(f'Main.Power={toggle}')
                        
                        if toggle == 'On':
                            on = False
                        
                            while not on:
                                time.sleep(1)
                        
                                try:
                                    if self.get('Main.Power?').split('=')[1] == 'On':
                                        on = True
                        
                                except:
                                    continue
                                
            case 'volume':
                
                n = self.get_volume_float()
                
                if not n:
                    return None
                
                steps = self.volume_stepper(fade_steps, float(n), float(v))

                for step in steps:
                    
                    self.post(f'Main.Volume={step}')
              
            case 'mute':

                match v:

                    case 'toggle':

                        status = self.get('Main.Mute?').split('=')[1]
                        toggle = 'On' if status == 'Off' else 'Off'
                        r = self.post(f'Main.Mute={toggle}')

            case 'source':

                r = self.post(f'Main.Source={v}')
            
            case 'basseq':

                match v:

                    case 'toggle':

                        status = self.get('Main.EQ?').split('=')[1]
                        toggle = 'On' if status == 'Off' else 'Off'
                        r = self.post(f'Main.EQ={toggle}')

        return r

    



