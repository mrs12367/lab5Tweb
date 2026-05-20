#!/usr/bin/env python3
import cgi
import datetime
import random

print("Content-Type: text/html\n")

form = cgi.FieldStorage()

# Preluare date
nume = form.getvalue('c-nume', '')
prenume = form.getvalue('c-prenume', '')
email = form.getvalue('c-email', '')
telefon = form.getvalue('c-telefon', '')
marca = form.getvalue('c-marca', '')
model = form.getvalue('c-model', '')
an = form.getvalue('c-an', '')
piesa = form.getvalue('c-piesa', '')
cantitate = form.getvalue('c-cantitate', '1')
livrare = form.getvalue('livrare', 'Ridicare')
obs = form.getvalue('c-obs', '')

# Generare număr comandă
now = datetime.datetime.now()
nr_comanda = f"AP-{now.year}-{now.month:02d}-{now.day:02d}-{random.randint(1000,9999)}"

print(f"""
<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <title>Comanda Confirmata</title>
    <style>
        body {{ font-family: "Times New Roman"; background: #e8f5e9; text-align: center; padding: 50px; }}
        .container {{ max-width: 700px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 15px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c6e49; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
        .success {{ color: #2c6e49; font-size: 1.2em; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>✅ Comanda a fost primită cu succes!</h1>
        <p class="success">Mulțumim pentru comandă, {prenume} {nume}!</p>
        
        <table>
            <tr><td><strong>Nr. Comandă</strong></td><td><strong>{nr_comanda}</strong></td></tr>
            <tr><td>Data</td><td>{now.strftime("%d.%m.%Y %H:%M")}</td></tr>
            <tr><td>Client</td><td>{prenume} {nume}</td></tr>
            <tr><td>Email</td><td>{email}</td></tr>
            <tr><td>Telefon</td><td>{telefon}</td></tr>
            <tr><td>Vehicul</td><td>{marca} {model} ({an})</td></tr>
            <tr><td>Piesa</td><td>{piesa}</td></tr>
            <tr><td>Cantitate</td><td>{cantitate} buc.</td></tr>
            <tr><td>Livrare</td><td>{livrare}</td></tr>
        </table>
        
        <p><strong>Observații:</strong><br>{obs if obs else '—'}</p>
        
        <hr>
        <p>Echipa noastră va verifica stocul și te va contacta în curând la numărul {telefon}.</p>
        <a href="/" style="color:#5f7f89;">← Înapoi la magazin</a>
    </div>
</body>
</html>
""")