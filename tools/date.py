from langchain_core.tools import tool
from datetime import datetime

@tool
def datetime_info() -> str:
    """Gunakan tool ini apabila membutuhkan informasi yang berhubungan dengan waktu,
    hari ini, tanggal, atau jam saat ini."""
    now = datetime.now()
    day_id = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"][now.weekday()]
    return f"Sekarang hari {day_id}, {now.strftime('%d %B %Y')} pukul {now.strftime('%H:%M')} WIB."
