import math

items = int(input("Number of the manufactured items ?"))
boxes = int(input("the number of items per box ?"))

num_boxes = math.ceil( items / boxes )

print(f"for {items} items packing {boxes} in each box, you will need {num_boxes} boxes")

