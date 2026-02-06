from django.http import HttpResponse

def home(request):
    html = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Cavaleiros de Ouro</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #0f172a;
                color: #e5e7eb;
                margin: 0;
                padding: 40px;
            }

            h1 {
                text-align: center;
                color: #facc15;
                margin-bottom: 30px;
            }

            .zodiaco {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 16px;
            }

            .card {
                background-color: #1e293b;
                border-radius: 8px;
                padding: 16px;
                border-left: 4px solid #facc15;
            }

            .signo {
                font-weight: bold;
                font-size: 18px;
                color: #fde047;
            }

            .cavaleiro {
                margin-top: 6px;
                font-size: 16px;
            }
        </style>
    </head>
    <body>

        <h1>Cavaleiros de Ouro do Zodíaco</h1>

        <div class="zodiaco">
            <div class="card"><div class="signo">Áries</div><div class="cavaleiro">Mu de Áries</div></div>
            <div class="card"><div class="signo">Touro</div><div class="cavaleiro">Aldebaran de Touro</div></div>
            <div class="card"><div class="signo">Gêmeos</div><div class="cavaleiro">Saga de Gêmeos</div></div>
            <div class="card"><div class="signo">Câncer</div><div class="cavaleiro">Máscara da Morte de Câncer</div></div>
            <div class="card"><div class="signo">Leão</div><div class="cavaleiro">Aiolia de Leão</div></div>
            <div class="card"><div class="signo">Virgem</div><div class="cavaleiro">Shaka de Virgem</div></div>
            <div class="card"><div class="signo">Libra</div><div class="cavaleiro">Dohko de Libra</div></div>
            <div class="card"><div class="signo">Escorpião</div><div class="cavaleiro">Milo de Escorpião</div></div>
            <div class="card"><div class="signo">Sagitário</div><div class="cavaleiro">Aiolos de Sagitário</div></div>
            <div class="card"><div class="signo">Capricórnio</div><div class="cavaleiro">Shura de Capricórnio</div></div>
            <div class="card"><div class="signo">Aquário</div><div class="cavaleiro">Camus de Aquário</div></div>
            <div class="card"><div class="signo">Peixes</div><div class="cavaleiro">Afrodite de Peixes</div></div>
        </div>

    </body>
    </html>
    """
    return HttpResponse(html)
