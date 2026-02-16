from django.shortcuts import render

def calcularimc(request):
    contexto = {}

    if request.method == 'POST':
        try:
            peso = float(request.POST.get('peso'))
            altura = float(request.POST.get('altura'))

           
            if peso <= 0 or altura <= 0:
                contexto['error'] = 'peso y altura deben ser positivos'
            else:
                imc = peso / (altura ** 2)

              
                if imc < 18.5:
                    categoria = 'bajo peso'
                elif imc < 25:
                    categoria = 'peso normal'
                elif imc < 30:
                    categoria = 'Sobrepeso'
                else:
                    categoria = 'Obesidad'

                contexto['imc'] = round(imc, 2)
                contexto['categoria'] = categoria

        except ValueError:
            contexto['error'] = 'Ingrese valores numericos validos.'

    return render(request, 'calculadora/calcular.html', contexto)

