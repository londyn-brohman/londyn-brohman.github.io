#Canada Crossing by Londyn Brohman
#Original finished November 2025 for COMP 1405 at Carleton University.
#Updated January 2027: tourists can die, and there are win and lose screens.
#This is the browser version: it uses web_library.py to draw on the page, and
#"async"/"await" so the page stays responsive while the game waits for the player.

#imports:
import web_library as my_library #draws the game on the web page
from web_library import input, input_number
import random
import sys


def sqrt(num:float)->float: #math import is no permitted so I made my own sqrt function using a binary search
    bot = 0
    top = num
    margin_of_error = 0.1
    mid = 0
    while (top - bot) > margin_of_error:
        mid = (bot + top) / 2
        if (mid**2) > num:
            top = mid
        else:
            bot = mid
    root = bot 
    return root
    
def render_splash_screen(TITLE:str)->None: 
    my_library.open_surf(TITLE) 
    
    my_library.fill_surf(84,16,18) #setting window colour to "heath"

async def render_title_border(TITLE:str)->None:
    
    my_library.draw_rect([100,140,440,110],[145,0,0],100) #adding shadow under main border
    my_library.draw_rect([100,140,440,100],[255,0,0],100) 
    
    #drawing outer rectangles that tie into the white border
    my_library.draw_rect([105,145,7,7],[255,255,255],2) #top left corner Rectangle
    my_library.draw_rect([525,145,7,7],[255,255,255],2) #top right corner Rectangle
    my_library.draw_rect([525,225,7,7],[255,255,255],2) #bottom left corner Rectangle
    my_library.draw_rect([105,225,7,7],[255,255,255],2) #bottom right corner Rectangle

    #drawing the lines that connects the corner rectangles to the main white border
    #inner horizontal lines
    my_library.draw_line([112,153],[117,153],[255,255,255],3) #top left horizontal line
    my_library.draw_line([112,223],[117,223],[255,255,255],3) #bottom left horizontal line
    my_library.draw_line([524,153],[519,153],[255,255,255],3) #top right horizontal line
    my_library.draw_line([524,223],[519,223],[255,255,255],3) #bottom right horizontal line

    #inner vertical lines
    my_library.draw_line([112,153],[112,158],[255,255,255],3) #top left vertical line
    my_library.draw_line([112,223],[112,218],[255,255,255],3) #bottom left vertical line
    my_library.draw_line([524,153],[524,158],[255,255,255],3) #top right vertical line
    my_library.draw_line([524,223],[524,218],[255,255,255],3) #bottom right vertical line  
    
    #outer horizontal lines
    my_library.draw_line([105,158],[112,158],[255,255,255],3) #top left outer horizontal line
    my_library.draw_line([105,218],[112,218],[255,255,255],3) #bottom left outer horizontal line
    my_library.draw_line([524,158],[531,158],[255,255,255],3) #top right outer horizontal line
    my_library.draw_line([524,218],[531,218],[255,255,255],3) #bottom right outer horizontal line    
    
    #outer vertical lines
    my_library.draw_line([117,153],[117,145],[255,255,255],3) #top left outer vertical  line
    my_library.draw_line([117,223],[117,231],[255,255,255],3) #bottom left outer vertical line
    my_library.draw_line([519,153],[519,145],[255,255,255],3) #top right outer vertical line
    my_library.draw_line([519,223],[519,231],[255,255,255],3) #bottom right outer vertical line  

    
    #drawing the outline that connects the corner lines togeth
    #horizontal lines
    my_library.draw_line([117,145],[519,145],[255,255,255],3)  #top horizontal line
    my_library.draw_line([117,231],[519,231],[255,255,255],3)  #bottom horizontal line
    #vertical lines
    my_library.draw_line([105,158],[105,218],[255,255,255],3) #top vertical line
    my_library.draw_line([531,158],[531,218],[255,255,255],3) #bottom horizontal line
    
    #drawing the title
    my_library.draw_text([145,0,0],175,TITLE)#adding shadow to title text
    my_library.draw_text([255,255,255],170,TITLE)
    
    #holding the window open for 3 seconds
    await my_library.hold_surf(30)

async def introductory_text(TITLE:str) ->None:   #displays introductory text
    print(f"\nWelcome to {TITLE}!")
    print(f"\nIn this game you will lead a group of young tourists as you embark on a roadtrip across Canada. From the Rockies to Parliament you will need to make critical decisions about supplies, navigation and survival as you face the fierce cold, danger in the wilderness, snowy terrain and car problems... good luck tourists!")
   
   #using boollean flag loop to ensure input is valid
    valid = False
    while valid ==False:
        y_n = (await input (f"\nWould you like to hear more about the journey before we continue? (Y/N)? ")).upper()        
        if y_n =="Y" or y_n=="N":
            valid=True
        else:
            print("Please input the letter 'Y' for yes and the letter 'N' for no.")

    if y_n == "Y": #if their answer is "Y", will elaborate on the story of the game
        print(f"\nTry your best to embark on a road trip nearly 5000km across Canada, filled with rivers, bad road conditions, wildlife and mountains! Will you try to take shortcuts through the unplowed roads or will you take long detours around them?")
        print(f"\nHow will you cross the lakes? Will you pay the ferry fee or will you try to sneak onto the boats so you don't have to pay the fee, or you can try to put floaties on your car and hope it doesn't sink.")
        print(f"\nWhat about supplies?  if you run low on food you can hope there's a store nearby or try your luck fishing in one of the many lakes, you might just catch a big ol' pickerel. Just watch out for pirates on the lakes.")
        print(f"\nIn the GTA you can try navigating the headaching traffic but if you're not stocked on Ibuprofen you will be better off taking the GO train")
        print(f"\nIf for some reason you don't survive - a bear attack or pirates steal your vehicle, or you run out of supplies or you die of migraines, don't give up! Try again.. and again.. until you become a Crossing Canada legend!")

async def character_selection()->int|int|float:  #returns character selection
    print(f"\nMany kinds of people have made the trip across Canada. You may:")
    print(" 1. Be a Lumberjack from The Rockies")
    print(" 2. Be a Hockey Player who loves the winter")
    print(" 3. Be a Torontonian who's rich")
    
    #using postconditon break loop to ensure input is valid
    while True:
        y_n = (await input (f"\nWould you like to learn about the differences between these choices? (Y/N)? ")).upper()
        if y_n =="Y" or y_n=="N":
            break
        else:
            print("Please input the letter 'Y' for yes and the letter 'N' for no.")

    if y_n == "Y": # if their answer is "Y", will elaborate on different classes
        print(f"\nCrossing Canada isn't easy but if you're a Lumberjack you'll be stronger and have better survival instincts, if you're a Hockey Player you will endure the winter better, and if you're a Torontonian you will have more money for supplies") 
    
    #using postconditon break loop to ensure input is valid
    while True:
        character = await input_number(f"\nInput your choice (1-3):\n")#collecting input for their start character class.
        if character >= 1 and character <= 3:
            break
        else:
            print("You must input an integer from 1 to 3")
    
    #initializing balance
    inital_currency = 10000 
    #Giving character class bonuses
    
    survival_instincts = 1.2 #lower is better, it means fewer random events
    if character == 1: #lumberjack
        survival_instincts = 0.9
    elif character == 2: #character == hockey player
        survival_instincts = 1
    elif character ==3: #character == torontonian
        inital_currency += 8000     
    return inital_currency,character,survival_instincts

async def start_location_selection()->int:   #returns location selection 
        
    print(f"\nYou must decide where your roadtrip will begin:")
    print(" 1. The Rockies")
    print(" 2. Toronto")
    print(" 3. Nunavut")
    
    #using boollean flag loop to ensure input is valid
    valid = False
    while valid==False:
        location = await input_number(f"Input your choice (1-3):\n") #collecting input for their start location
        if location >=1 and location<=3:
            valid=True
        else:
            print("You must input an integer from 1 to 3")
    return location-1

async def start_date_selection()->int:  #returns selection for the startdate
    print(f"\nIt is 2025. You must decide what month your roadtrip will begin:")
    print(" 1. November")
    print(" 2. December")
    print(" 3. January")
    print(" 4. February")
    print(" 5. March")
    
    #using boollean flag loop to ensure input is valid
    valid = False
    while valid==False:
        date = await input_number(f"Input your choice (1-5):\n") #collecting input for their start date.
        if date >=1 and date<=5:
            valid=True
        else:
            print("You must input an integer from 1 to 5")
             
    
    
    #breaking down two months into subclasses
    
    if date == 1: #if date == november
        print(f"\nYou can choose to start early November or late November.")
        print(f"\nIf you start Early November the days will be longer but you will have more encounters with animals.")
        print(f"\nIf you start Late November there will be less encounters with wild animals but the days will be shorter") 
        
        print(f"\n  1. Early November")
        print(f"\n  2. Late November")
        #using boollean flag loop to ensure input is valid
        valid = False
        while valid==False:
            sub_date = await input_number(f"Input your choice (1-2):\n") #collecting input for their sub date.
            if sub_date >=1 and sub_date<=2:
                valid=True
            else:
                print("You must input an integer that is 1 or 2")
             
     
        #changing date to a value which repersents early or late November
        if sub_date ==1:
            date = 1.1  #1.1 represents early november
        elif sub_date ==2:
            date = 1.2  #1.2 represents late november
    elif date == 5:# if date == march
        print(f"\nYou can choose to start early March or late March.")
        print(f"\nIf you start Early March there will be less encounters with wild animals but the days will be shorter") 
        print(f"\nIf you start Late March the days will be longer but you will have more encounters with animals.")

        
        print(f"\n  1. Early March")
        print(f"\n  2. Late March")
        #using boollean flag loop to ensure input is valid
        valid = False
        while valid==False:
            sub_date = await input_number(f"Input your choice (1-2):\n") #collecting input for their sub date.
            if sub_date >=1 and sub_date<=2:
                valid=True
            else:
                print("You must input an integer that is 1 or 2")
             
             #changing date to a value which repersents early or late March
        if sub_date ==1:
            date = 5.1 #5.1 represents early march
        elif sub_date ==2:
            date = 5.2    #5.2 represents late march     
    return date
    
async def party_member_selection()->list:   #Gets party member names
    while True:
        party_members=[]
        party_members.append((await input(f"What is the first name of your tourist leader?\n: "))) #collecting input and appending party leader
        print(f"\nWhat are the names of the other four members of your tourist group?")
        print(f"  1. {party_members[0]}")
        #looping to collect input for the rest of the party members
        for i in range(2,6):
            party_members.append((await input(f"  {i}. ")))
        #using boollean flag loop to ensure input is valid
        valid = False
        while valid ==False:
            y_n = (await input("Are these names acceptable(Y/N): ")).upper()
            if y_n =="Y" or y_n=="N":
                valid=True
            else:
                print("Please input the letter 'Y' for yes and the letter 'N' for no.")
        if y_n =="Y": #breaking the loop if the names are acceptable
            break
    return party_members

def capitialize_character(lower_case_character:chr)->chr: #takes single character as an arg and returns it capitalized
    ascii_lower_case = ord(lower_case_character)
    if ascii_lower_case < 97 or ascii_lower_case > 122: #leaving anything that isn't a-z alone
        return lower_case_character
    capital_character = chr(ascii_lower_case-32) 
    
    return capital_character
    
def format_party_names(text_list:list)->list: #removes unwanted characters and capitalizes party member names
    unwanted_characters = "!,.@*#$%^&()+=`~_'"
    #making lowercase and removing unwanted characters
    for i in range (len(text_list)):
        if text_list[i] !='' and (len(text_list[i]) >0):
            text_list[i]=text_list[i].lower()
            for character in unwanted_characters:
                text_list[i]=text_list[i].replace(character,'')
        if text_list[i].strip()=='': #giving a name to anyone left blank
            text_list[i]=f"Tourist {i+1}"
        else:
            text_list[i]=text_list[i].strip()                
            #splitting into lists and capitalizing first letters
            text_list[i] = list(text_list[i])
            #capitializing first character if there's no space in front of it:
            if text_list[i][0] != ' ':
                text_list[i][0] = capitialize_character(text_list[i][0])
                
            for i_2 in range (1,len(text_list[i])):
                if text_list[i][i_2-1]==' ' or text_list[i][i_2-1]=='-':
                    text_list[i][i_2] = capitialize_character(text_list[i][i_2])               
            text_list[i]= ''.join(text_list[i])
    return text_list
    
async def item_purchase(item:str,cost:float,description:str)->int|float:   #gets a singular purchase with arguments passed through
    quantity = await input_number(f"{description} How much {item} would you like to buy? ")
    while quantity<0:
        quantity = await input_number("You can't buy less than 0. How many would you like? ")
    total= cost*quantity
    return quantity,total

def initialize_date_list(start_date:float)->list: #initializes the date
    #date list formatted : Y,M,D,H
    if start_date == 1.1: #early  november
        date = [2025,10,10,0]
    elif start_date == 1.2: #late november 
        month_index=10
        date = [2025,10,25,0]
    elif start_date ==2: #december
        month_index=11
        date = [2025,11,1,0]
    elif start_date ==3: #January
        month_index=0
        date = [2025,0,1,0]
    elif start_date ==4: #February
        month_index= 1
        date = [2025,1,1,0]
    elif start_date ==5.1: #early march
        month_index= 2
        date = [2025,2,10,0]        
    elif start_date ==5.2:   # late march
        month_index= 2
        date = [2025,2,25,0]   
        
    return date
    
def initialize_sprite_data()->list: #initalizes sprite data
    sprite_data = []
    sprite_data.append(my_library.read_sprite("sprites/wagon_sprite.png"))
    sprite_data.append(my_library.read_sprite("sprites/background_sprite.png"))
    sprite_data.append(my_library.read_sprite("sprites/road_sprite.png"))
    sprite_data.append(my_library.read_sprite("sprites/building_sprite_0.png"))
    sprite_data.append(my_library.read_sprite("sprites/building_sprite_1.png"))
    sprite_data.append(my_library.read_sprite("sprites/building_sprite_2.png"))
    sprite_data.append(my_library.read_sprite("sprites/building_sprite_3.png"))
    sprite_data.append(my_library.read_sprite("sprites/building_sprite_4.png"))
    sprite_data.append("") #Append nothing to the list because it will be replaced in the next step
    
    return sprite_data
   
def set_back_building(destination:str,DESTINATIONS:list)->str: #sets the background building based on location
    if destination==DESTINATIONS[0]: # The rockies
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_9.png")
    elif destination==DESTINATIONS[1]: #Toronto
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_10.png")
    elif destination==DESTINATIONS[2]:#Nunavut
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_11.png")
    elif destination==DESTINATIONS[3]:#Vancouver
       build_sprite_data=my_library.read_sprite("sprites/building_sprite_5.png")
    elif destination==DESTINATIONS[4]:#Ottawa
       build_sprite_data=my_library.read_sprite("sprites/building_sprite_6.png")
    elif destination==DESTINATIONS[5]:#Quebec City
       build_sprite_data=my_library.read_sprite("sprites/building_sprite_7.png")
    elif destination==DESTINATIONS[6]:#Edmonton
       build_sprite_data=my_library.read_sprite("sprites/building_sprite_8.png")
    elif destination==DESTINATIONS[7]:#Yellowknife
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_12.png")
    elif destination==DESTINATIONS[8]:#Winnipeg
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_14.png")
    elif destination==DESTINATIONS[9]:#Halifax
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_13.png")
    elif destination==DESTINATIONS[10]:#PEI
        build_sprite_data=my_library.read_sprite("sprites/building_sprite_15.png")
    return build_sprite_data

async def render_travel_screen(sprite_data:list,x_positions:list,destination:str,distance:int,date:list,pace:float,MONTHS:list)->None: #Returns True to continue False to end the loop
    #Animation
    #Reseting background, car, and dispaying new text
    my_library.blit_image(0,sprite_data[1],0)   
    my_library.blit_image(500,sprite_data[0],255)   
    #Resetting the positon variables if they slide off screen and reseting their random sprite
    if x_positions[0]>=640:
        x_positions[0]=-100
    elif x_positions[1]>= 640:
        x_positions[1]=-100
    elif x_positions[2]>=640:
        x_positions[2]=-100    
    elif x_positions[3]>=615:
        x_positions[3]=-100
    elif x_positions[4]>=294:
        x_positions[4]=0    
    elif x_positions[5]>=635:
        x_positions[5]=300
  
    #increasing x values so the buildings move
    # Moving buildings at different speeds to create paralax effect
    x_positions[0]+=(2*pace)   #sky scraper 1 position
    x_positions[1]+=(2*pace) #sky scraper 2 position
    x_positions[2]+=(2*pace) #sky scraper 3 position
    x_positions[3]+=(0.5*pace) #Parliament position
    x_positions[4]+=(4.5*pace) #town house position
    x_positions[5]+=(8*pace) #roadline position
        
    #Back row building 

    my_library.blit_image(x_positions[3],sprite_data[8],23)    
    #middle row sky scrapers     
        
    my_library.blit_image(x_positions[0],sprite_data[3],-20) 
    my_library.blit_image(x_positions[1],sprite_data[4],-20) 
    my_library.blit_image(x_positions[2],sprite_data[5],-20) 
        
    #front row houses
    my_library.blit_image(x_positions[4],sprite_data[7],150)   
    my_library.blit_image(x_positions[4]-300,sprite_data[7],150) 
    my_library.blit_image(x_positions[4]+300,sprite_data[7],150) 
    my_library.blit_image(x_positions[4]+600,sprite_data[7],150) 
 
    #road lines
    my_library.blit_image(x_positions[5]-670,sprite_data[2],300) 
    my_library.blit_image(x_positions[5]+335,sprite_data[2],300) 
    my_library.blit_image(x_positions[5],sprite_data[2],300)   
    my_library.blit_image(x_positions[5]-335,sprite_data[2],300) 
        
    #Displaying Text
    my_library.render_smaller_text("white",20,"black",15,f"{MONTHS[0][date[1]]}, {date[2]}, {date[0]}",320,15) 
    my_library.render_smaller_text("white",360,"black",20,f"Distance to Next Destination: {max(distance,0):.0f} km",320,20) 
    my_library.render_smaller_text("white",400,"black",20,f"Next Destination: {destination}",320,20) 

    #update and delay
    my_library.display_update()
    await my_library.wait_delay(10)
    
async def location_decision(location:int,DESTINATIONS:list,ADJACENCY_LIST:list,MONTHS:list,date:list,LOCATION_DICT:dict)->int: # displays when location changes
    my_library.fill_surf(84,16,18)
    my_library.render_smaller_text("white",30,"black",14,LOCATION_DICT[DESTINATIONS[location]],320,14)
        
    my_library.render_smaller_text("white",400,"black",30,DESTINATIONS[location],320,30) 
    my_library.blit_image(250,set_back_building(DESTINATIONS[location],DESTINATIONS),200)
    my_library.display_update()
    
    print(f"\nYou've reached {DESTINATIONS[location]}!")
    print("-"*30)
    print(f"Date: {MONTHS[0][date[1]]}, {date[2]}, {date[0]}")
    print("-"*30)
    
    
    print(f"Select your next destination")
    
    for i in range(len(ADJACENCY_LIST[location])):
        print(f"{i+1}. {DESTINATIONS[ADJACENCY_LIST[location][i]]}")
    print(f"{len(ADJACENCY_LIST[location])+1}. Quiz (for resources)")
    print("...")
    print("9. Exit without saving")
    
    selection=await input_number(": ")
    while (selection < 1 or selection >len(ADJACENCY_LIST[location])+1) and selection !=9:
        print(f"Input a valid selection (1-{len(ADJACENCY_LIST[location])+1}) or 9")
        selection=await input_number(": ")
    if selection ==len(ADJACENCY_LIST[location])+1: #return -2 to indicate loop quiz loop
        return -2
    if selection==9: # return 9 to end the program
        return -1
    else:
        destination_index=ADJACENCY_LIST[location][selection-1] #index in "DESTINATIONS" list of where the user is going
        return destination_index
        
def read_file_into_dict(FILE_NAME:str)->dict: #takes file name and returns dictionary split by \n and :
    file = open(FILE_NAME,'r')
    text = file.read()
    file.close()
    
    text = text.split('\n') #split by line

    for i in range(len(text)): #splitting by colon
        temp_text=text[i]
        first_colon =   temp_text.find(':')
        if first_colon!=-1:
            text[i]=[]
            text[i].append(slice_string(0,first_colon,temp_text))
            text[i].append(slice_string(first_colon+1,len(temp_text),temp_text))
    info_dict ={}
    # inserting newline at the first space after index 50:

    for i_2 in range(len(text)): #adding split text into dictionary
        if len(text[i_2])==2:
            info_dict[text[i_2][0]] = text[i_2][1]
  
    return info_dict      

def display_status(party_members:list,inventory:list)->None: #shows who is alive and what supplies are left
    print(f"Group: {', '.join(party_members)}")
    print(f"Supplies: {inventory[0]} lbs food, {inventory[1]} bear spray, {inventory[2]} coffee, {inventory[3]} car batteries, {inventory[4]} ibuprofen")

def display_ending(result:str,party_members:list,group_size:int,destination:str,total_distance:float,days:int)->None: #win or lose screen
    if result == "win":
        my_library.fill_surf(24,92,60) #green
        heading = "You made it!"
        message = f"Your group reached {destination}"
    else:
        my_library.fill_surf(84,16,18) #same dark red as the title screen
        heading = "Game over"
        message = f"Nobody made it to {destination}"
    my_library.draw_text([0,0,0],105,heading) #shadow
    my_library.draw_text([255,255,255],100,heading)
    my_library.render_smaller_text("white",210,"black",14,message,320,16)
    my_library.render_smaller_text("white",270,"black",14,f"Survivors: {len(party_members)} of {group_size}",320,16)
    my_library.render_smaller_text("white",330,"black",14,f"{total_distance:.0f} km in {days} days",320,16)
    my_library.display_update()

    print()
    print("-"*30)
    print(heading)
    print(f"{message}.")
    print("-"*30)
    if result == "win":
        print(f"Survivors: {', '.join(party_members)}")
        if len(party_members) == group_size:
            print("Everyone survived. You're a Crossing Canada legend!")
    else:
        print("Your whole group died. Stock up on supplies and try again!")
    print(f"You travelled {total_distance:.0f} km in {days} days.")

async def option_display(pace:int,date:list,event:str,party_members:list,inventory:list,PACES:list,MONTHS:list)->int|int: #prompting user with option on new days and random events
    #setting pace display text
    if pace==1:
        pace_display_text=PACES[1]
    elif pace==1.5:
        pace_display_text=PACES[2]
    elif pace ==0.5:
        pace_display_text=PACES[0]
        
    print(f"\n{event}\n")
    print("-"*30)
    print(f"Date: {MONTHS[0][date[1]]}, {date[2]}, {date[0]}")
    print("-"*30)
    print(f"Current Pace: {pace_display_text}")
    display_status(party_members,inventory)
    print()
    print("1. Continue")
    print("2. Change Pace")
    print("3. Quiz (for resources)")
    print("...")
    print("9. Exit without saving")
    selection = await input_number(": ")
    while (selection <1 or selection>3) and selection!=9:
        print("Please input a valid selection (1-3 or 9)")
        selection = await input_number(": ")
        
    if selection ==2: #prompting user to change pace 
        while True:
            print("1. Treading Lightly")
            print("2. Steady Hauling")
            print("3. Burning Rubber")
            pace_selection=await input_number(": ")
            while pace_selection <1 or pace_selection>3:
                print("Please input a valid selection (1-3)")
                pace_selection = await input_number(": ")     
            if pace_selection==1:
                pace = 0.5
            elif pace_selection==2:
                pace=1
            elif pace_selection==3:
                pace=1.5
            while True: #loop for ensuring the user inputs a valid yes or no selection
                y_n= (await input(f"You have selected {PACES[pace_selection-1]}. Do you wish to continue? (Y/N):")).upper()
                if y_n == "Y" or y_n == "N":
                    break
                else: 
                    print("Please input the letter 'Y' for yes and the letter 'N' for no.")
            if y_n == "Y":
                break

    return pace,selection
    
def execute_random_event(party_members:list,inventory:list,distance:int,EVENTS:list,EVENT_KEY:str)->list|int|str:#returns new inventory and distance and the event to display to user. Removes anyone who dies from party_members
    if len(party_members)>1: #the leader is only at risk once everyone else is gone
        name_i = random.randint(1,len(party_members)-1)
    else:
        name_i = 0
    random_name = party_members[name_i]
    died = False
    event = random.randint(0,(len(EVENTS)-1))
    
    #getting event display text
    name_index = EVENTS[event].find(EVENT_KEY)
    if name_index!=-1: #ensuring event does need random name replaced
        lower_sub_string = slice_string(0,name_index,EVENTS[event])
        upper_sub_string = slice_string(name_index+len(EVENT_KEY),len(EVENTS[event]),EVENTS[event])
        event_display_text = lower_sub_string+random_name+upper_sub_string
    else:
        event_display_text = EVENTS[event]
    #responding to each event by delaying time or lowering inventory amount
    if event == 0:
        if inventory[4] >0: #checking if they have ibuprofen
            inventory[4]-=1
            display_text = f"You've used one ibuprofen tablet: {inventory[4]} tablets left"
        else:
            display_text = f"You have no Ibuprofen... {random_name} died"
            died = True
    elif event ==1:
        if inventory[1]>0: # checking if they have bear spray
            inventory[1]-=1
            display_text = f"You used one can of bearspray: {inventory[1]} cans left"
        else:
            display_text = f"You have no Bear Spray... {random_name} died"
            died = True
    elif event ==2:
        if inventory[0]>=50: # checking if they have at least 50 lbs of food
            inventory[0]-=50
            display_text = f"You had to use 50 lbs of food: {inventory[0]} lbs left"
        else:
            display_text = f"You don't have enough food... {random_name} died"
            died = True
    elif event ==3:
        if inventory[2]>=5: # checking if they have at least 5 cups of coffee
            inventory[2]-=5
            display_text = f"You've used 5 cups of coffee: {inventory[2]} cups left"
        else:
            display_text = f"You don't have enough coffee... {random_name} died"
            died = True
    elif event ==4:
        inventory[2]=0        #setting coffee to 0
        display_text = "You now have no coffee left"
   
    elif event ==5:
        if inventory[3]>0: # checking if they have at least 1 car battery
            inventory[3]-=1
            display_text = f"You've used 1 car battery: {inventory[3]} left"
        else:
            distance+=500
            display_text = "You don't have any batteries, there will be a significant time delay."  
    elif event >=6:
        display_text = "There will be a time delay."  
        distance+=200
    if died:
        party_members.pop(name_i)
    my_library.render_smaller_text("red",200,"black",17,event_display_text,320,17) 
    my_library.render_smaller_text("white",240,"black",17,display_text,320,17)
    my_library.display_update()
    return inventory,distance,f"{event_display_text}\n{display_text}"

def slice_string(start:int,stop:int,text:str)->str:
    text= list(text)
    return_text = []
    for i in range (start,stop):
        return_text.append(text[i])
    return_text = ''.join(return_text)
    return return_text

def calculate_distance(current_location_i:int,next_location_i:int,DESTINATION_COORDS:list)->float:
    #formula for calculating distance between coords is :
    #  sqrt((x_0-x_1)^2 + (y_0-y_1)^2)
    
    LATITUDE_TO_KM = 111
    LONGITUDE_TO_KM = 85
    x = ((DESTINATION_COORDS[current_location_i][0] - DESTINATION_COORDS[next_location_i][0])*LATITUDE_TO_KM)**2
    y = ((DESTINATION_COORDS[current_location_i][1] - DESTINATION_COORDS[next_location_i][1])*LONGITUDE_TO_KM)**2
    
    distance = sqrt(x+y)
    #DISTANCE is a rough estimate based of coordinates latitude and longitude conversions are not perfect. 
    return distance

def display_credits()->None:    #displays credits to user
    
    print(f"\nCredits")
    print("Wagon Sprite: Reference from 'Game-icons.net': https://game-icons.net/1x1/delapouite/city-car.html")
    print("Building Sprites: Resource from 'Microsoft Copilot':https://copilot.microsoft.com/")
    print("Background and Roadline Sprites: Created by Londyn Brohman using microsoft paint.")
    print("font: 'Pixelated Elegance' from 'fontspace.com': https://www.fontspace.com/category/8-bit")    
    print("Browser version, deaths and endings: added January 2027 with help from Claude, by Anthropic")
    print("Location info and quiz code: generated by LLM, Generated with the help of ChatGPT, by OpenAI and accessed September 1, 2025")
    
#Chat GPT Functions  

def parse_quiz_data(quiz_dict: dict[str, list[str]]) -> dict[str, list[tuple[str, list[str], str]]]:  #this function was generated type hinted and entirely created by ChatGPT with minor tweaks to syntax
    """
    Parses a quiz dictionary where each location has a list with one string containing
    multiple questions separated by '_'. Each question is in the format 'question; *correct,answer1,answer2'.

    Returns a dictionary where each location maps to a list of tuples:
    (question, [answers], correct_answer)
    """
    parsed_dict: Dict[str, List[Tuple[str, List[str], str]]] = {}

    for location, q_lines in quiz_dict.items():
        parsed_dict[location] = []

        # Join all strings in the list (in case there are multiple) and split by '_'
        full_text = "".join(q_lines)  # remove extra spaces
        questions = [q.strip() for q in full_text.split('_') if q.strip()]

        for q_str in questions:
            if ';' not in q_str:
                continue  # skip malformed strings
            question_part, answers_part = q_str.split(';', 1)
            answers_raw = [ans.strip() for ans in answers_part.split(',') if ans.strip()]

            # Identify correct answer (starts with *) and remove '*'
            answers = [ans.lstrip('*') for ans in answers_raw]
            correct_answer = next((ans.lstrip('*') for ans in answers_raw if ans.startswith('*')), "")

            parsed_dict[location].append((question_part.strip(), answers, correct_answer))

    return parsed_dict

async def ask_random_question(questions: list[tuple[str, list[str], str]]) -> bool:#this function was generated type hinted and entirely created by ChatGPT with minor tweaks to syntax
    """
    Selects a random question from the list, shuffles answer options,
    prompts the user, and checks if the answer is correct.
    
    Args:
        questions (List[Tuple[str, List[str], str]]): List of question tuples 
            in the format (question, [answers], correct_answer)
    
    Returns:
        bool: True if the user answers correctly (award), False otherwise.
    """
    print()
    if not questions:
        print("No questions available.")
        return False

    # Pick a random question
    question, answers, correct_answer = random.choice(questions)

    # Shuffle answers so correct answer isn't always first
    shuffled_answers = answers[:]
    random.shuffle(shuffled_answers)

    # Display the question and answers
    print(f"\nQuestion: {question}")
    for i, ans in enumerate(shuffled_answers, 1):
        print(f"{i}. {ans}")

    # Get user input
    while True:
        user_input = (await input("Enter the number of your answer: ")).strip()
        if user_input.isdigit() and 1 <= int(user_input) <= len(shuffled_answers):
            user_choice = shuffled_answers[int(user_input) - 1]
            break
        else:
            print(f"Please enter a number between 1 and {len(shuffled_answers)}.")

    # Check answer
    if user_choice == correct_answer:
        print("Correct! You earned an award!")
        return True
    else:
        print(f"Incorrect. The correct answer was: {correct_answer}")
    print()
    return False

def reward_inventory(award: bool, inventory: list[int]) -> list[int]:#this function was generated type hinted and entirely created by ChatGPT with minor tweaks to syntax
    """
    Updates the user's inventory if the quiz answer was correct.
    Randomly selects one item from the inventory and increases it by a random amount.
    
    Inventory indices:
        [0] food
        [1] bearspray
        [2] coffee
        [3] car batteries
        [4] ibuprofen

    Args:
        award (bool): Whether the user answered the quiz question correctly.
        inventory (List[int]): Current inventory list.

    Returns:
        List[int]: Updated inventory list.
    """
    if not award:
        print("No inventory bonus this time.")
        return inventory

    # Randomly select an inventory index to increase
    index = random.randint(0, len(inventory) - 1)

    # Randomly determine the increase amount
    increase = random.randint(1, 5)  # You can adjust the range as needed

    # Update the inventory
    inventory[index] += increase

    # Item names for messaging
    item_names = ["food", "bear spray", "coffee", "car batteries", "ibuprofen"]
    item_name = item_names[index]

    print(f"You earned a bonus! {item_name.capitalize()} increased by {increase}.")

    return inventory 
    
async def main()->None: # main function which will run the whole program
    
    #---determining whether program is in debug mod or not---
    DEBUG_FLAG = "DEBUG"
    debug_mode = False
    if len(sys.argv)>=2:
        if sys.argv[1] == DEBUG_FLAG:
            
            debug_mode=True
            print("*** DEBUG MODE ***")



    #---Defining known variables at their initial values---

    shop_prices = [3.55,100.00,55.70,550.00,98.99]  #in order food,bearspray,coffee,batteries,ibuprofen 
    inventory = [0,0,0,0,0] #""
    pace = 1
    
    #---Non Global GLobal Constants---
    QUIZ_DICT = read_file_into_dict('quiz_questions.txt')
    QUIZ_DICT = parse_quiz_data(QUIZ_DICT)

    LOCATION_DICT = read_file_into_dict("dictionary_text.txt")
    TITLE = "Canada Crossing"
    ADJACENCY_LIST = [[6,7],[4,5],[7],[6],[1,5,10],[1,4,8,9],[0,3,8],[0,2],[5,6,9],[5,8,10],[4,9]] #contains values from adjecancy map to make the jounrney non-linear
    DESTINATIONS = ["The Rockies","Toronto","Nunavut","Vancouver","Ottawa","Quebec City","Edmonton","Yellowknife","Winnipeg","Halifax","Prince Edward Island"]
    # rough coordinates of all the locations to calculate distances
    DESTINATION_COORDS = [(51.4215, -116.4745), (43.651070, -79.347015),  (70.2998, -83.1076), (49.282729, -123.120738),  (45.421530, -75.697193), (46.813878, -71.207981),  (53.546167, -113.493823), (62.4540, -114.3718), (49.895136, -97.138374), (44.648764, -63.575239), (46.2500, -63.1167)]

    MONTHS = [["January","February","March","April","May","June","July","August","September","October","November","December"],[31,28,31,30,31,30,31,31,30,31,30,31]] #contains each month of the year and the amount of days in them
    PACES=["Treading Lightly","Steady Hauling","Burning Rubber"]
    if debug_mode==True:
        EVENTS = ["RANDOM_NAME has a Headache due to traffic!","RANDOM_NAME encountered a bear in the woods!","RANDOM_NAME is FAMISHED!","RANDOM_NAME didn't get any sleep!"]
    else:
        EVENTS = ["RANDOM_NAME has a Headache due to traffic!","RANDOM_NAME encountered a bear in the woods!","RANDOM_NAME is FAMISHED!","RANDOM_NAME didn't get any sleep!","Jim Bortons burnt your coffee!","Your group's car battery died!","There's a Moose blocking the Road!","You got a flat tire!"]

    EVENT_KEY = "RANDOM_NAME"
    if debug_mode==False:
        #Rendering introductory screen:
        render_splash_screen(TITLE)
        await render_title_border(TITLE)
        #---Introductory Text---
        await introductory_text(TITLE)
        #---Character Selection---

    balance,character,survival_instincts = await character_selection()
    #---Location selection---
    destination_index=await start_location_selection()
    #---Start date selection---
    start_date = await start_date_selection()
    #---Getting Group Members Names---
    party_members = await party_member_selection()
    party_members = format_party_names(party_members)
    #---Check for unique combinations---
    
    combo = 0 #combo will be the variable keeping track of whether or not there is any special modifers for the user
    
    if character == 1 and destination_index == 0: #character ==  lumber jack and location ==  the rockies 
        print(f"\nYou Selected to be a LumberJack and Start in The Rockies! You will receive the hometown starter bonus.")
        print("This means you will start with extra food and supplies for your journey")
        combo = 1 #setting combo to 1 so player can recieve their bonuses for selecting this combination
        
    if character == 3 and not destination_index == 1: #character == 3 means theyre a torontonian and not location==1 means they did not select Toronto as their starting location
        print(f"\nYou Selected to be a Torontonian and not start in Toronto! You will receive the far from home bonus.")
        print("This means you will start with cheaper prices in the shop because everything costs more in Toronto")
        combo = 2 #setting combo to 2 so player can recieve their bonuses for selecting this combination
        
    #character == 2 means they're a hockey player or locaton==3 means they selected january as their start date and combo == 0 means they don't have a prior combo so they can't get more than 1 combo    
    if character == 2 or start_date == 3 and combo==0: 
        print(f"\nYou Selected to be a Hockey Player or Selected to start in January! You will receive the winter lover bonus")
        print("This means you will start with extra car batteries")
        combo = 3 #setting combo to 3 so player can recieve their bonuses for selecting this combination
 
    #---Applying starter stats and bonuses---

    #giving combo bonuses
    if combo == 1: #hometown starter bonus
  
        inventory[0]+=100 #increasing food
        inventory[2]+=20 #increasing coffee
        inventory[4]+=5 #increasing ibuprofen
        
    elif combo == 2:#far from home bonus
        #multiplying shop prices by 0.8 to make them %20 cheaper
        for i in range(len(shop_prices)):
            shop_prices[i]*=0.8
        
    elif combo == 3: #Winter lover bonus
        inventory[3] += 3 #increasing car batteries

    #---Shop---
    #creating matrix containing all necassary arguments for the shop
    shop_properties = [["food",f"I charge ${shop_prices[0]:.2f} per pound for food. I recommend you get at least 150lbs a person."],["Bear Spray",f"I charge ${shop_prices[1]:.2f} per can of bear spray. I recommend you buy at least 10 cans."],["Coffee",f"I charge ${shop_prices[2]:.2f} per cup of coffee. I recommend you buy at least 50 cups of coffee."],["car battery",f"I charge ${shop_prices[3]:.2f} per car battery. I recommend you buy at least 3 car batteries."],["ibuprofen",f"I charge ${shop_prices[4]:.2f} per tablet of ibuprofen. I recommend you buy at least 10 tablets."]]
    print()    
    print(f"WELCOME TO THE SHOP!\n")
    print("Before leaving you should buy equipment and supplies for your journey")
    print(f"You have ${balance:.2f} in cash, however you don't have to spend it all now.\n")
    
    for i in range(len(shop_properties)):
        while True: #loop to ensure they inputed the correct amount of items
            while True: #loop to ensure they input an amount they can afford

                quantity,total = await item_purchase(shop_properties[i][0],shop_prices[i],shop_properties[i][1])

                if total<=balance: # Ensure that the group can afford to buy the amount of items they wanted
                    break
                else:
                    max_quantity = balance//shop_prices[i] #getting the max amount of items the user can by using floor divison
                    print(f"insufficient funds. You can only afford to purchase {max_quantity:.0f}\n")
                    print(f"Please input another value\n")
               
            print(f"You will be purchasing {quantity} {shop_properties[i][0]} for ${quantity*shop_prices[i]:.2f}\n")
            while True: #loop for ensuring the user inputs a valid yes or no selection
                y_n= (await input("Would you like to continue? (Y/N):")).upper()
                if y_n == "Y" or y_n == "N":
                    break
                else: 
                    print("Please input the letter 'Y' for yes and the letter 'N' for no.")
            if y_n=="Y":
                balance-=total
                print(f"\nYou have purchased {quantity} of {shop_properties[i][0]}. your new balance is ${balance:.2f}.\n")     
                inventory[i]+=quantity
                break
    print(f"Your final balance is: {balance:.2f}") 

    #---Main Game Loop---
    my_library.load_smaller_text_font("small_text_font.ttf")    
    sprite_data = initialize_sprite_data()
    my_library.open_surf(TITLE)
    date = initialize_date_list(start_date)
    
    #the goal is the far side of the country from where they start
    if destination_index == 1: #Toronto
        goal_index = 3 #Vancouver
    else:
        goal_index = 10 #Prince Edward Island
    print(f"\nYour goal: get to {DESTINATIONS[goal_index]} with at least one tourist alive!")
    
    group_size = len(party_members)
    result = "playing" #changes to "win", "lose" or "quit"
    total_distance = 0
    days = 1
    EVENT_CHECK_KM = 100 #how often there is a chance of a random event
    
    while result == "playing":
        #_displaying destination to user and allowing them to decide next location_
        previous_dest_index = destination_index
        while True:
            print()
            display_status(party_members,inventory)
            print(f"Goal: {DESTINATIONS[goal_index]}")
            destination_index=await location_decision(previous_dest_index,DESTINATIONS,ADJACENCY_LIST,MONTHS,date,LOCATION_DICT)  
            if destination_index == -2: #running the quiz, then asking for a destination again
                success= await ask_random_question(QUIZ_DICT[DESTINATIONS[previous_dest_index]])
                inventory = reward_inventory(success,inventory)                
            else: 
                break
        if destination_index == -1: #ending if they decide to quit
            result = "quit"
            break
        my_library.open_surf(TITLE)
        #_resetting/initializing variables between destinations_
        sprite_data[8]=set_back_building(DESTINATIONS[destination_index],DESTINATIONS)  #changing background building to be relevant to next destination
        x_positions = [0,250,570,100,300,0]
        distance = calculate_distance(previous_dest_index,destination_index,DESTINATION_COORDS)
        km_since_check = 0
        
        while distance >0 and result == "playing":  #loop from one destination to the next  
            distance-=pace
            total_distance+=pace
            km_since_check+=pace
            await render_travel_screen(sprite_data,x_positions,DESTINATIONS[destination_index],distance,date,pace,MONTHS)   
            stop_message = "" #stays empty if there is nothing to stop for
            
            #managing time
            date[3]+=0.1 #increasing hours
            if date[3] >=24:
                date[3]=0
                date[2]+=1 #increasing day
                days+=1
                if date[2] > MONTHS[1][date[1]]:
                    date[2]=1
                    date[1]+=1 #increasing month
                    if date[1]>11:
                        date[1]=0 
                        date[0]+=1 #increasing year
                if date[2]==25 and date[1]==11: #displaying christmas
                    stop_message = "Merry Christmas!"
                else:
                    stop_message = "It's a new day!"
                    
            #generating chances of a random event happening every 100km
            if km_since_check>=EVENT_CHECK_KM: 
                km_since_check = 0
                event_chance= int(10*survival_instincts) #survival instincts effects their odds of a random event
                if debug_mode or random.randint(0,event_chance) >=7: #in debug mode an event always happens
                    inventory,distance,event = execute_random_event(party_members,inventory,distance,EVENTS,EVENT_KEY)
                    if stop_message == "":
                        stop_message = event
                    else:
                        stop_message = f"{stop_message}\n{event}"
                    if len(party_members)==0: #everyone is dead
                        print(f"\n{stop_message}")
                        await my_library.wait_delay(3000) #giving them time to read what happened
                        result = "lose"
            
            #_prompting user with decision at each new day or event_
            if stop_message != "" and result == "playing":
                pace,selection = await option_display(pace,date,stop_message,party_members,inventory,PACES,MONTHS) 
                if selection ==3:
                    success= await ask_random_question(QUIZ_DICT[DESTINATIONS[destination_index]])
                    inventory = reward_inventory(success,inventory)                            
                elif selection ==9:
                    result = "quit"
                    
        if result == "playing" and destination_index == goal_index:
            result = "win"
    
    if result == "win" or result == "lose":
        display_ending(result,party_members,group_size,DESTINATIONS[goal_index],total_distance,days)
    display_credits()

await main() #calling upon main function to start program