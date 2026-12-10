from flask import Flask,render_template

app = Flask(__name__)

@app.route('/home')
def homepage():
    return render_template('homepage.html')

@app.route('/about')
def about():
    datas = ['Timur','Nurik','Aydos']
    return render_template('about.html',datas=datas)



if  __name__=='__main__':
    app.run(debug=True)