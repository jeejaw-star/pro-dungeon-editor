import generator,sys,random
names=["Dungeon","Temple of Cats","Ocean Dungeon","Evil Castle","Forest Dungeon"]
try:
    if sys.argv[1] == "-load" or sys.argv[1] == "-l":
        load_file=sys.argv[2]
    else:
        load_file=None
    if sys.argv[1] == "help" or sys.argv[1] == "h":
        print("How to use pdc:")
        print("Type pdc load <name> to load a dungeon")
        print("Type pdc to launch")
        print("You can view dungeon, reload dungeon, quit, reload room, save dungeon, and load dungeon.")
        sys.exit()
except:
    pass
y=input("Do you want to see the logs?\n")
if y == "no":
    view_logs=False
else:
    view_logs=True
dungeon=generator.Dungeon(random.choice(names),view_logs,load_file=load_file)
while True:
    x=input("What do you want to do?\n")
    if x == "view dungeon":
        print(dungeon)
    elif x == "reload dungeon":
        dungeon=generator.Dungeon(random.choice(names),view_logs=view_logs)
    elif x == "quit":
        sys.exit()
    elif x == "reload room":
        room = int(input("What room do you want to reload?\n"))-1
        dungeon.reload_room(room,view_logs)
    elif x == "save dungeon":
        file=input("What folder do you want to save it to?\n")
        print("Saving...")
        dungeon.save(file)
        print("Saved!")
    elif x == "load dungeon":
        folder=input("What is the name of the folder?\n")
        print("Loading...")
        dungeon.load(folder)
        print("Loaded!")
    elif x == "test dungeon":
        dungeon.test()
    elif x == "change item in room":
        dungeon.change_item()
