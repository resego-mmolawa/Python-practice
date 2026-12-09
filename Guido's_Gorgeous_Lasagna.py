EXPECTED_BAKE_TIME = 40
print(EXPECTED_BAKE_TIME)

def bake_time_remaining(actualMins):
    timeRemaining = EXPECTED_BAKE_TIME - actualMins
    return timeRemaining

print (bake_time_remaining(30))

def preparation_time_in_minutes(numberOfLayers):
    minsPerLayer = 2
    minSpent = numberOfLayers * 2
    return minSpent

print (preparation_time_in_minutes(2))

def elapsed_time_in_minutes(numberOfLayers, actualMinsCooking):
    minsPerLayer = 2
    minSpentOnLasagna = numberOfLayers * minsPerLayer
    cookTime = minSpentOnLasagna + actualMinsCooking
    return cookTime

print (elapsed_time_in_minutes(3, 20))
