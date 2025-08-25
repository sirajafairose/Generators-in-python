#Temperature Sensor Stream

import random

def sensor_stream():
    """Infinite generator simulating sensor readings."""
    value = None
    while True:
        # if send() gives an override value, use it
        if value is None:
            reading = random.randint(50, 105)   # simulate sensor reading
        else:
            reading = value
            value = None  # reset after using override

        # yield the reading, and allow overrides with send()
        value = yield reading


# --- Using iter(callable, sentinel) ---
# callable = lambda: next(gen)
gen = sensor_stream()
stream = iter(lambda: next(gen), 101)  # stops automatically when sentinel 101 is reached

print("Sensor readings (break if > 100):")
for reading in stream:
    print("Reading:", reading)
    if reading > 100:   # safety break (shouldn’t happen since sentinel = 101)
        print("⚠️ ALERT: Critical temperature!")
        break

# --- Demonstrating send() override ---
print("\nInjecting manual override values using send():")
gen = sensor_stream()
print(next(gen))          # start generator
print(gen.send(85))       # inject override
print(gen.send(95))       # inject override
print(gen.send(101))      # injecting sentinel manually
