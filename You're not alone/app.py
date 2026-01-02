from flask import Flask, render_template, request, redirect

app = Flask(__name__)

messages = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        message = request.form.get('message')
        color = request.form.get('color')

        if message:
            messages.append({
                'text': message,
                'color': color
            })

        return redirect('/')

    return render_template('index.html', messages=messages)


if __name__ == '__main__':
    app.run(debug=True)
