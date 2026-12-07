# Meme Coin Guardian

Bot Telegram per monitorare nuovi pool Solana. **Questa versione è solo di monitoraggio: non compra né vende token e non usa wallet o chiavi private.**

## Comandi Telegram
- `/start` avvia il monitoraggio dei nuovi pool.
- `/stop` ferma il monitoraggio.
- `/status` mostra lo stato.
- `/help` mostra i comandi.

Solo l'utente Telegram indicato in `ADMIN_TELEGRAM_ID` può usare il bot.

## Configurazione
1. Crea un bot con BotFather e copia il token.
2. Imposta le variabili d'ambiente:
   - `TELEGRAM_BOT_TOKEN`: token del bot.
   - `ADMIN_TELEGRAM_ID`: il tuo ID numerico Telegram.
   - `SCAN_INTERVAL_SECONDS`: intervallo di scansione (facoltativo, predefinito 60).
3. Installa le dipendenze: `pip install -r requirements.txt`
4. Avvia: `python main.py`

Puoi copiare `.env.example` in `.env` per eseguire il bot localmente. **Non caricare mai `.env` su GitHub.**

## Nota importante
- Il rilevamento dei pool non certifica che un token sia sicuro.
- I dati pubblici possono essere incompleti o in ritardo.
- Questa versione non effettua trading reale, non custodisce fondi e non promette profitti.
- GitHub Actions è usato solo per i test: non è un servizio gratuito garantito per tenere un bot Telegram sempre acceso.
