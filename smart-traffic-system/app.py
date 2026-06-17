from flask import Flask, render_template
from vehicle_detection import count_vehicles

app = Flask(__name__)

@app.route("/")
def home():

    vehicles = count_vehicles("static/traffic.jpg")

    # Density Classification
    if vehicles <= 15:
        density = "Low"
        green_time = 15

    elif vehicles <= 25:
        density = "Medium"
        green_time = 30

    else:
        density = "High"
        green_time = 45

    # Alert System
    if density == "High":
        alert = "🚨 Heavy Traffic Detected"

    elif density == "Medium":
        alert = "⚠️ Moderate Traffic"

    else:
        alert = "✅ Traffic Flow Normal"

    return render_template(
        "index.html",
        vehicles=vehicles,
        density=density,
        green_time=green_time,
        alert=alert
    )

if __name__ == "__main__":
    app.run(debug=True)