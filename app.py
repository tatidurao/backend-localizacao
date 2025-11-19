from flask import Flask, request
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

EMAIL_REMETENTE = "tatila.bd@gmail.com"
SENHA = "ntyb ronm wqyf rlgv"   # senha de app do Gmail
EMAIL_DESTINO = "tatila.bd@gmail.com"

# ROTA PRINCIPAL OBRIGATÓRIA
@app.get("/")
def home():
    return {"status": "Servidor funcionando"}

@app.post("/localizacao")
def receber_localizacao():
    dados = request.get_json()

    latitude = dados.get("latitude")
    longitude = dados.get("longitude")
    precisao = dados.get("precisao")

    corpo_email = f"""
📍 NOVA LOCALIZAÇÃO RECEBIDA:

Latitude: {latitude}
Longitude: {longitude}
Precisão: {precisao} metros

Google Maps:
https://www.google.com/maps?q={latitude},{longitude}
"""

    msg = MIMEText(corpo_email)
    msg["Subject"] = "Localização enviada pelo site"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = EMAIL_DESTINO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
        servidor.login(EMAIL_REMETENTE, SENHA)
        servidor.send_message(msg)

    return {"status": "ok"}


