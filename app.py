from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json

    people = int(data['people'])
    temp = int(data['temp'])
    ventilation = data['ventilation']
    air = data['air']

    vf = 20 if ventilation == 'low' else 10 if ventilation == 'medium' else 5
    oxygen = 100 - (people * 5) - vf

    airflow = 30 if ventilation == 'low' else 60 if ventilation == 'medium' else 90
    tempScore = 100 if 22 <= temp <= 26 else 60

    productivity = (oxygen * 0.4) + (airflow * 0.3) + (tempScore * 0.3)

    risk = 'High' if oxygen < 70 else 'Medium' if oxygen < 85 else 'Low'

    suggestions = []
    if oxygen < 75:
        suggestions.append("Improve ventilation")
    if temp > 28:
        suggestions.append("Reduce temperature")
    if air == 'poor':
        suggestions.append("Add indoor plants")
    if not suggestions:
        suggestions.append("Environment is optimal")

    return jsonify({
        'oxygen': oxygen,
        'productivity': productivity,
        'risk': risk,
        'suggestions': suggestions
    })

if __name__ == '__main__':
    app.run(debug=True)