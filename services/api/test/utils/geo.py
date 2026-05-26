CITIES = [
    {"name": "Pune", "lat": 18.5204, "lng": 73.8567},
    {"name": "Mumbai", "lat": 19.0760, "lng": 72.8777},
    {"name": "Nashik", "lat": 19.9975, "lng": 73.7898}
]

def nearest_city(lat, lng):
    best = None
    best_score = 999999

    for city in CITIES:
        dist = abs(city["lat"] - lat) + abs(city["lng"] - lng)

        if dist < best_score:
            best_score = dist
            best = city["name"]

    return best