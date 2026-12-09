def is_criticality_balanced(temperature, neutrons_emitted):
    if temperature < 800 and neutrons_emitted > 500 and (temperature * neutrons_emitted) < 500000:
        return True
    elif temperature > 800 or neutrons_emitted < 500 or (temperature * neutrons_emitted) > 500000:
        return False
    else:
        return False

#print(is_criticality_balanced(500, 1000))

def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    percentage_value = (generated_power/theoretical_max_power)*100

    if percentage_value < 30:
        return "black"
    elif percentage_value >= 30 and percentage_value < 60:
        return "red"
    elif percentage_value >= 60 and percentage_value < 80:
        return "orange"
    else:
        return "green"

# print(reactor_efficiency(800, 50, 15000))

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    criticality = temperature * neutrons_produced_per_second

    if criticality < (90 / 100 * threshold):
        return "LOW"
    elif criticality == threshold:
        return "NORMAL"
    elif criticality >= (threshold - (10 / 100 * threshold)) and criticality <= (threshold + (10 / 100 * threshold)):
        return "NORMAL"
    else:
        return "DANGER"

# print (fail_safe(100, 66, 5000))
