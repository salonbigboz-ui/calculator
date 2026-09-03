python
from flask import Flask, render_template, request

app = Flask(__name__)

# هادي هي دالة الحاسبة f(x,y) = النتيجة
# f(x,y) = x + y

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = ""
    if request.method == 'POST':
        x = float(request.form['x'])
        y = float(request.form['y'])
        op = request.form['op']
        
        if op == '+': result = x + y
        if op == '-': result = x - y
        if op == '*': result = x * y
        if op == '/': result = x / y if y != 0 else "ممنوع القسمة على 0"
    
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True
