import os
from twilio.rest import Client
from apscheduler.schedulers.blocking import BlockingScheduler
from pytz import timezone
from dotenv import load_dotenv

load_dotenv()

TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_TOKEN = os.getenv('TWILIO_TOKEN')
FROM_WA = os.getenv('FROM_WA')
TO_WA = os.getenv('TO_WA')

def kirim_notifikasi(pesan):
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        message = client.messages.create(
            body=pesan,
            from_=FROM_WA,
            to=TO_WA
        )
        print(f"Sukses kirim: {pesan} | ID: {message.sid}")
    except Exception as e:
        print(f"Gagal kirim: {e}")

def job_30_menit():
    kirim_notifikasi("🔔 Siap-siap! Market buka 30 menit lagi (08:30 WIB). Cek watchlist kamu.")

def job_5_menit():
    kirim_notifikasi("⚠️ Fokus! Market buka 5 menit lagi (08:55 WIB). Siapkan order.")

def job_buka():
    kirim_notifikasi("🚀 MARKET OPEN (09:00 WIB)! Gas trading. Good luck.")

scheduler = BlockingScheduler()
zona_waktu = timezone('Asia/Jakarta')

scheduler.add_job(job_30_menit, 'cron', day_of_week='mon-fri', hour=8, minute=30, timezone=zona_waktu)

scheduler.add_job(job_5_menit, 'cron', day_of_week='mon-fri', hour=8, minute=55, timezone=zona_waktu)

scheduler.add_job(job_buka, 'cron', day_of_week='mon-fri', hour=9, minute=0, timezone=zona_waktu)

print("Bot Market Alert berjalan... Menunggu jam bursa.")
scheduler.start()