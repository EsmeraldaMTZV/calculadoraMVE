from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Bienvenido a mi calculadora en Python</h1>'
'<h2>Para sumar ingresa lo siguiente en el navegador http://127.0.0.1:5000/suma/v1/v2</h2>'
'<h2>Para restar ingresa lo siguiente en el navegador http://127.0.0.1:5000/resta/v1/v2</h2>'
'<h2>Para multiplicar ingresa lo siguiente en el navegador http://127.0.0.1:5000/multiplicacion/v1/v2</h2>'
'<h2>Para dividir ingresa lo siguiente en el navegador http://127.0.0.1:5000/divsion/v1/v2</h2>'
'<h2>Para maximo ingresa lo siguiente en el navegador http://127.0.0.1:5000/max/v1/v2</h2>'

@app.route('/suma/<v1>/<v2>')
def suma(v1,v2):
    f=int(0)
    sum1= int(v1)
    sum2= int(v2)
    
    f= sum1 + sum2
    return(f"El resultado de la suma es {f}")

@app.route('/resta/<v1>/<v2>')
def resta(v1,v2):
     f=int(0)
     rest1= int(v1)
     rest2= int(v2)
    
     f= rest1 - rest2
     return(f"El resultado de la resta es {f}")
 
@app.route('/multiplicacion/<v1>/<v2>')
def multiplicacion(v1,v2):
     f=int(0)
     multi1= int(v1)
     multi2= int(v2)
    
     f= multi1 * multi2
     return(f"El resultado de la multiplicacion es {f}")
 
@app.route('/division/<v1>/<v2>')
def division(v1,v2):
     f=int(0)
     div1= int(v1)
     div2= int(v2)
    
     f= div1 / div2
     return(f"El resultado de la division es {f}")
 
@app.route('/maximo/<v1>/<v2>')
def maximo(v1, v2):
    num1= int(v1)
    num2= int(v2)
    mayor = max(num1, num2)
    return f"El número mayor entre {num1} y {num2} es {mayor}"


if __name__ == '__main__':
    app.run(debug=True)