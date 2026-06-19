from flask import Flask, render_template, request

FAI = Flask(__name__)

@FAI.route('/htmlforms.html', methods=['GET', 'POST'])
def htmlforms():
    if request.method == 'POST':
        username = request.form['un']
        password = request.form['pw']

        return render_template(
            'webforms.html',
            username=username,
            password=password
        )

    return render_template('htmlforms.html')

if __name__ == '__main__':
    FAI.run(debug=True)