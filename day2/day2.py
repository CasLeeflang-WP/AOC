
with open('input.txt') as file:

    inputs = [line.rstrip() for line in file][0]
    waypoint = ['r','o','y','g','b','v'] 
    waypoints = waypoint * (len(inputs))
    distance = 0
    max_distance = 0

    while len(inputs) > 0:
        index = 0

        max_distance = 0

        for input in waypoint:                      
            if input in inputs:                     
                index = waypoints.index(input)      
            
                if index > max_distance:            
                    max_distance = index
                    character_to_strip_index = inputs.index(input)

        waypoints = waypoints[index + 1 :]  

        distance += (max_distance + 1)

        inputs = inputs[:character_to_strip_index] +  inputs[character_to_strip_index + 1 :]

print(distance)