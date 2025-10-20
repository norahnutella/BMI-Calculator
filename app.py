from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    bmi = None
    category = None
    if request.method == 'POST':
        try:
            height_cm = float(request.form.get('height_cm', 0))
            weight_kg = float(request.form.get('weight_kg', 0))
            height_m = height_cm / 100.0
            if height_m > 0:
                bmi = weight_kg / (height_m * height_m)
                bmi = round(bmi, 2)
                # Determine category
                if bmi < 18.5:
                    category = "Underweight"
                elif 18.5 <= bmi < 24.9:
                    category = "Normal"
                elif 25 <= bmi < 29.9:
                    category = "Overweight"
                else:  # bmi ≥ 30
                    category = "Obese"
            else:
                category = "Invalid height"
        except ValueError:
            category = "Invalid input"

    return render_template('index.html', bmi=bmi, category=category)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
