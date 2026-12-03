import subprocess
import json

OUTPUT = "ergebniss.txt"

class Monitor:
    def __init__(self, data):
        
        self.id = data["id"]
        self.name = data["name"]
        self.width = data["width"]
        self.height = data["height"]
        self.scale = data["scale"]
        self.x = data["x"]
        self.y = data["y"]
        self.position = f"{self.x}x{self.y}"
        self.refreshRate = round(data["refreshRate"])
        self.mode = ""
        self.mode += f"{self.width}x{self.height}@{self.refreshRate}"
    

def get_json():
    data = subprocess.run(["hyprctl", "monitors", "-j"], capture_output=True, text=True)
    json_data = json.loads(data.stdout)
        
    return json_data    


def create_config(monitors: list):
    with open(OUTPUT, "w") as f:
        pass


    with open(OUTPUT, "w") as datei:
        datei.write('''---------------------------------------------------------------
-- Monitors
---------------------------------------------------------------\n \n''')
        for i in range(0,len(monitors)):
            output = monitors[i].name
            mode = monitors[i].mode
            position = monitors[i].position
            scale = 1

            datei.write(f'hl.monitor({{output = {output}, mode = "{mode}", position = "{position}", scale = "{scale}" }})\n')


def main():
    raw_data = get_json()
    by_id = {mon["id"]: mon for mon in raw_data}
    
    monitor_objects = []

    for mon in raw_data:
        m = Monitor(mon)
        monitor_objects.append(m)

    create_config(monitor_objects)


if __name__ == "__main__":
    main()