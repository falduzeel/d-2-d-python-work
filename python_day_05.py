from flask import Flask, render_template, request, flash, redirect, url_for
import math

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-this'

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    shape = None
    formula = None
    input_value = None
    
    if request.method == 'POST':
        shape_type = request.form.get('shape')
        
        if shape_type == 'circle':
            radius = request.form.get('radius')
            if radius and float(radius) > 0:
                radius = float(radius)
                result = math.pi * radius * radius
                formula = f'π × r² = {radius}²'
                input_value = radius
                shape = 'circle'
                
        elif shape_type == 'square':
            side = request.form.get('side')
            if side and float(side) > 0:
                side = float(side)
                result = side * side
                formula = f'a² = {side}²'
                input_value = side
                shape = 'square'
    
    return render_template('calculator.html', 
                         result=result, 
                         shape=shape, 
                         formula=formula, 
                         input_value=input_value)

if __name__ == '__main__':
    app.run(debug=True)