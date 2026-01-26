import os
class Room():
    def __init__(self,view_logs=False,generate=True, item1=None,item2=None,monster=None,exits=None):
        if generate:
            self.seed()
            import random
            materials=[]
            for i in range(10):
                materials.append("leather")
            for i in range(5):
                materials.append("iron")
            for i in range(3):
                materials.append("diamond")
            materials.append("admantine")
            self.items={0:"coin",1:"sword",2:"{} shield".format(random.choice(materials)),3:"voidcrystal",4:"{} helmet".format(random.choice(materials)),5:"{} breastplate".format(random.choice(materials)),6:"{} leggings".format(random.choice(materials)),7:"{} boots".format(random.choice(materials)),8:"full set of {} armor".format(random.choice(materials)),9:"ruby"}
            self.generate(self.seed_n,self.items,view_logs)
        else:
            self.item1=item1
            self.item2=item2
            self.items1=[item1,item2]
            self.monster=monster
            self.exits=exits
        
    def seed(self):
        import random
        x=[]
        for i in range(4):
            x.append(str(random.randint(0,9)))
        self.seed_n = "".join(x)
    def generate(self,seed,items,view_logs=False):
        from tqdm import tqdm
        import time
        with tqdm(total=4, desc="Generating Room", unit="step", disable=not view_logs) as pbar:
            pbar.set_postfix_str("Getting seed...")
            time.sleep(1)
            seed1=list(str(seed))
            for i in range(4):
                seed1[i] = int(seed1[i])
            pbar.update(1)
            
            pbar.set_postfix_str("Generating items...")
            time.sleep(1.2)
            self.item1=items[seed1[0]]
            self.item2=items[seed1[1]]
            if self.item1==self.item2:
                self.item1=f"2 {self.item1}s"
                self.item2=None
            pbar.update(1)
            
            pbar.set_postfix_str("Generating monsters...")
            time.sleep(1)
            if seed1[2] <=4:
                self.monster=0
            else:
                self.monster=1
            pbar.update(1)
            pbar.set_postfix_str("Creating exits...")
            
            time.sleep(1)
            self.exits=seed1[3]%5
            pbar.update(1)
            pbar.set_description_str("Done!")
    def __repr__(self):
        if self.item2:
            return f"Room with a {self.item1} and a {self.item2} in it, {int(self.monster)} monster(s) and {self.exits} exit(s)"
        else:
            return f"Room with {self.item1} in it, {int(self.monster)} monster(s) and {self.exits} exit(s)"
    def change_item(self, old_item, new_item):
        item=self.items1.index(old_item)
        if item == 0:
            self.item1=new_item
        else:
            self.item2=new_item
class Dungeon():
    def __init__(self,name,view_logs=False,load_file=None):
        if load_file:
            self.load(load_file)
            self.name=name
        else:
            self.name=name
            self.rooms=[]
            for i in range(5):
                print(f"Generating room {i+1}...")
                self.rooms.append(Room(view_logs))
    def __repr__(self):
        return f"{self.name}.\nRooms:\n1: {self.rooms[0]}\n2: {self.rooms[1]}\n3: {self.rooms[2]}\n4: {self.rooms[3]}\n5: {self.rooms[4]}"
    def reload_room(self,room,view_logs):
        self.rooms[room] = Room(view_logs=view_logs)
    def save(self,filename):
        os.makedirs(filename,exist_ok=True)
        for i in range(5):
            filename1=f"{i}_{filename}"
            path=os.path.join(filename, filename1)
            
            with open(f"{path}.dun", "w") as file:
                    room=self.rooms[i]
                    file.write(f"{room.item1}\n")
                    if room.item2:
                        file.write(f"{room.item2}\n")
                    else:
                        file.write("\n")
                    file.write(f"{room.monster}\n")
                    file.write(f"{room.exits}\n")
    def load(self,folder):
        from pathlib import Path
        files=Path(folder)
        files=sorted(files.glob("*.dun"))
        self.rooms=[]
        for file in files:
            with open(file,"r") as file1:
                x=file1.readlines()
                self.rooms.append(Room(generate=False, item1=x[0].strip(),item2=x[1].strip(), monster=int(x[2].strip()), exits=int(x[3].strip())))
    def test(self):
        r1=self.rooms[0]
        r2=self.rooms[1]
        r3=self.rooms[2]
        r4=self.rooms[3]
        r5=self.rooms[4]
        current_room=r1
        #dungeon format: [{room:[n,e,s,w]},{room2:[n,e,s,w]}...]
        dungeon=[{r1:[r2,r3,r4,r5]},{r2:[None,None,r1,None]},{r3:[None,None,None,r1]},{r4:[r1,None,None,None]},{r5:[None,r1,None,None]}]
        directions={"n":0,"e":1,"s":2,"w":3}
        while True:
            if current_room==r1:
                room1=1
            elif current_room==r2:
                room1=2
            elif current_room==r3:
                room1=3
            elif current_room==r4:
                room1=4
            elif current_room==r5:
                room1=5
            print(f"You are in a {current_room.__repr__().lower()}")
            command=input("What do you want to do?\n")
            if command in ["n", "e", "s", "w"]:
                current_room_dict = dungeon[room1 - 1] 
            
                exits_list = current_room_dict[current_room]
                
                target_room = exits_list[directions[command]]
                
                if target_room:
                    current_room = target_room
                else:
                    print("You can't go that way.")
            elif command == "quit":
                return
            else:
                print("You can't do that.")
    def change_item(self):
        room = int(input("What room has the item you want to change?"))-1
        item1=input("What item do you want to change?")
        item2=input("What do you want to change it to?")
        self.rooms[room].change_item(item1,item2)
