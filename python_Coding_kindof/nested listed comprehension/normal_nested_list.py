current_level = [1,2,3,4,5]
next_level = []
for node in current_level:
    for child in (node.left, node.right):
        if child:
            next_level.append(child)
current_level = next_level