current_level = [1,2,3,4,5]
current_level = [child for node in current_level for child in (node.left, node.right) if child]