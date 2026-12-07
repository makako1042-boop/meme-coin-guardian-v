import asyncio
import os

from telegram import Update
from telegram.ext import ContextTypes

from scanner import scan_new_pools


def is_admin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    user = update.effective_user
    admin_id = context.application.bot_data.get("admin_id")
    return bool(user and admin_id and user.id == admin_id)


async def reject_non_admin(update: Update) -> None:
    if update.effective_message:
        await update.effective_message.reply_text("⛔ Comando riservato all'amministratore.")


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_admin(update, context):
        await reject_non_admin(update)
        return
    current = context.application.bot_data.get("scanner_task")
    if current and not current.done():
        await update.effective_message.reply_text("Monitoraggio già attivo. Usa /status.")
        return

    stop_event = asyncio.Event()

    async def notify(message: str) -> None:
        await context.bot.send_message(chat_id=update.effective_chat.id, text=message)

    interval = int(os.getenv("SCAN_INTERVAL_SECONDS", "60"))
    task = asyncio.create_task(scan_new_pools(notify, stop_event, interval))
    context.application.bot_data["scanner_task"] = task
    context.application.bot_data["stop_event"] = stop_event
    await update.effective_message.reply_text(
        "🟢 Monitoraggio avviato. Rilevo nuovi pool Solana; nessun acquisto o vendita viene eseguito."
    )


async def stop_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_admin(update, context):
        await reject_non_admin(update)
        return
    stop_event = context.application.bot_data.get("stop_event")
    task = context.application.bot_data.get("scanner_task")
    if stop_event:
        stop_event.set()
    if task and not task.done():
        await update.effective_message.reply_text("🛑 Arresto del monitoraggio richiesto.")
    else:
        await update.effective_message.reply_text("Il monitoraggio è già fermo.")


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_admin(update, context):
        await reject_non_admin(update)
        return
    task = context.application.bot_data.get("scanner_task")
    active = bool(task and not task.done())
    await update.effective_message.reply_text(
        "🟢 Monitoraggio attivo (solo avvisi)." if active else "⚪ Monitoraggio fermo."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_admin(update, context):
        await reject_non_admin(update)
        return
    await update.effective_message.reply_text(
        "Comandi disponibili:\n/start - avvia il monitoraggio\n"
        "/stop - ferma il monitoraggio\n/status - stato del bot\n"
        "/help - aiuto\n\nVersione di monitoraggio: non esegue trading."
    )
