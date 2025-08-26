cell_size=50
map_data=None
player_x=0
player_y=0
score=0
game_over=False
def setup():
    global map_data, cell_size,player_x,player_y,score,game_over
    size(700,600)
    background(0)
    map_data=loadStrings("meow.txt")    
    for row_index,row in enumerate(map_data):
        for col_index,symbol in enumerate(row):
            if symbol=="S":
                player_x=col_index
                player_y=row_index
def draw():
    global map_data, cell_size,player_x,player_y,score,game_over 
    for row_index,row in enumerate(map_data):
        for col_index,symbol in enumerate(row):
            x=col_index*cell_size
            y=row_index*cell_size
            

    
            if symbol=="#":
                fill(100)
                
            elif symbol ==".":
                fill(128)
                
            elif symbol =="S":
                fill(255,0,0)
                
            elif symbol =="T":
                fill(0,0,255)
                
            elif symbol =="E":
                fill(0,255,0)
                
            else:
                fill(0)
            noStroke()
            square(x,y,cell_size)
     
    fill(255,0,0)       
    circle(player_x*cell_size+cell_size/2,player_y*cell_size+cell_size/2,cell_size/2)
    fill(225)
    textSize(20)
    text("Score:"+str(score),10,height-10)
         
    if game_over:
        background(0,0,0)
        textSize(40)
        textAlign(CENTER,CENTER)
        fill(255,0,0)
        text('Game Over!!\n You have reached the exit.' ,width/2,height/2)
        text("Score:"+str(score),width/2,height/2+100)
def keyPressed():
    global map_data, cell_size,player_x,player_y,game_over,score
    dx=0
    dy=0
    if keyCode==LEFT:
        dx=-1
    elif keyCode==RIGHT:
        dx=1
    elif keyCode==UP:
        dy=-1
    elif keyCode==DOWN:
        dy=1
        
    new_x=player_x+dx
    new_y=player_y+dy
    if new_x<0 or new_x>=len(map_data[0]):
        return
    if new_y<0 or new_y>=len(map_data):
        return
    target_tile=map_data[new_y][new_x]
    if target_tile=="#":
        score-=5
        fill(255)
        textSize(15)
        text("THIS IS A WALL",100,height-30)
    if target_tile!="#":
        player_x=new_x
        player_y=new_y
        
    if target_tile=="T":
        score+=10
        map_data[new_y]=replace_tile(map_data[new_y],new_x,".")
        fill(255)
        textSize(15)
        text("YOU GOT THE TREASURE",100,height-30)
    elif target_tile=="E":
        game_over=True
        print("EXIT")

def replace_tile(symbol,index,new_symbol):
    return symbol [:index]+new_symbol+symbol[index+1:]


        
