from flask import Flask, render_template
from madinfo import meteorData
from mad import calculation

app = Flask(__name__)

@app.route('/')
def main():
    result1 = meteorData()
    result2 = calculation(result1)
    return render_template(
        "index.html",
        meteor_name=result1["meteor_name"],
        meteor_diameter=result1["diameter_m"],
        meteor_volume=result1["volume"],
        meteor_impactProbablity=result1["impact_probablity"],
        meteor_mass=result2["meteor_mass"],
        meteor_impactVelocity=result2["meteor_impactVelocity_mps"],
        meteor_kineticEnergy=result2["meteor_kineticEnergy"],
        meteor_kineticEnergyMagatons=result2["meteor_kineticEnergy_megatons"],
        meteor_craterSize=result2["meteor_carterSize_m"],
        meteor_blastRadius=result2["meteor_blastRadius_km"],
        meteor_earthquakeMagnitude=result2["meteor_earthquakeMagnitude"]
    )
@app.route('/info')
def info():
    return render_template('info.html')

if __name__ == "__main__":
    app.run(debug=True)
