#I played with my brother and my neighbor. That was fun and they're waiting for the part two.
#I added else condition to invalid question, and a a possible to keep gaming.

history = input('You wake up in an unfamiliar room. There is only one door in front of you. Do you want to OPEN or WAIT? ')
history = history.lower() 
print()
if history == 'open':
   history11 = input('The door opens revealing a hallway of an apparently abandoned school. You go out and look around. On the RIGHT side you see the silhouette of a large outfit in the corner of the wall. On the LEFT side you see trophies and books thrown in front of a door and in FRONT, there is a window that leads outside. Which side do you choose? ')
   if history11.lower() =='right':
       print('After walking a little and approaching the large outfit, you realize it is just the janitors outfit. It is wet and covered in paint. Then, you come back. ')
   elif history11.lower() =='front':
       print('After reaching the window, you realize that it is actually a television on, and there is no way out. So you turn it off. ')
   elif history11.lower() =='left':
       print('After reaching the trophies and books, you start to remove them. Then suddenly a trophy hits your head. You pass out and wake up in the main hall. where there are 3 exits. What are your next choices likely to be?')
   else:
       print('try again, please! \n ')

elif history ==  'wait':
    history22 = input('After 3 hours, the lights turn off. You do not see anything. SCREAM or take a NAP ?')
    if history22.lower() =='scream':
       print('After screaming, someone break the wall and find you. CONGRATULATIONS! (or not?) ')
    elif history22.lower() =='nap':
        print ('you decided to take a nap, then you wake up in a strange place and you are tied up feeling without oxygen, after struggling you see that there are not many options other than waiting... END.')
    else:
        print('Invalid response. Please try again. \n ')

else: 
    history33 = input(' Invalid choice, someone knocks the door... OPEN or do NOTHING? ')
    if history33.lower() =='open':
        print('Something hits you hard, and you wake up in the class room alone. END ')
    elif history33.lower() =='nothing':
        print('The door opens... then: "SCREAMS!!!" You faint. END' )
    else:
        print ('try again.')
        
    
