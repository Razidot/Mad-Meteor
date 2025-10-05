import random
import requests
import math

def meteorData():
    URL = "https://ssd-api.jpl.nasa.gov/sentry.api"
    response = requests.get(URL)
    data = response.json()["data"]  
    rnd_int = random.randint(0, len(data) - 1)
    rnd_meteor = data[rnd_int]
    met_name = rnd_meteor.get("fullname")
    met_diameter_m = float(rnd_meteor.get("diameter", 0))
    met_velocity_km = float(rnd_meteor.get("v_inf", 0))
    met_ImpactVelocity_kmps = math.sqrt((met_velocity_km ** 2) + (11.2 ** 2))
    met_volume_m = (4 / 3) * math.pi * ((met_diameter_m / 2) ** 3)
    met_impectProbablity = rnd_meteor.get("ip")

    meteor_data = {
        "meteor_name": met_name,
        "diameter_m": met_diameter_m,
        "velocity_km": met_velocity_km,
        "impact_velocity": met_ImpactVelocity_kmps,
        "volume": met_volume_m,
        "impact_probablity": met_impectProbablity
    }

    return meteor_data

