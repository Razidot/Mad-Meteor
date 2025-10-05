import math 

def calculation(data : dict , density = None):
    meteor_data = data
    density_type = {
        "C_type" : 1400, # Carbon composition
        "S_type" : 3000,  # Stony composition
        "SI_type" : 4500,  # Stony-Iron Composition
        "M_type" : 7800   # Metalic composition
    }
    if density != None :
        try :
            if isinstance(density, str):
                met_density = density_type[density]
            else:
                met_density = density
        except Exception as e :
            return "invalid density "
    else :
        met_density = density_type["S_type"]
    met_mass_kg = met_density * meteor_data["volume"]
    met_impactVelocity_mps = float(meteor_data["impact_velocity"] * 1000)
    met_kineticEnergy = float((1/2) * met_mass_kg * ( met_impactVelocity_mps ** 2))
    energy_MT = met_kineticEnergy / 4.184e15
    crater_m = 1.61 * ((met_density / 2500) **0.333 ) * ((met_mass_kg/met_density)** 0.333) * (meteor_data["volume"] ** 0.44)
    blastRadius_km = 0.28 * (energy_MT ** 0.33)
    e = 1e-5 * met_kineticEnergy
    earthquakeMagnitude = (math.log10(e) - 4.8)/1.5
    
    meteor_data_drived = {
        "meteor_mass" : met_mass_kg, 
        "meteor_impactVelocity_mps" : met_impactVelocity_mps,
        "meteor_kineticEnergy" : met_kineticEnergy,
        "meteor_kineticEnergy_megatons" : met_kineticEnergy,
        "meteor_carterSize_m" : crater_m,
        "meteor_blastRadius_km" : blastRadius_km,
        "meteor_earthquakeMagnitude": earthquakeMagnitude
    }
    return meteor_data_drived
