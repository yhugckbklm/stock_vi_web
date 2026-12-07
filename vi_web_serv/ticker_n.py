import json
from pathlib import Path
import requests

HEADERS = {
    "User-Agent": "stockweb nihilis44@gmail.com",
    "Accept-Encoding": "gzip, deflate",
}


def fetch_sec_tickers() -> list[dict]:
    url = "https://www.sec.gov/files/company_tickers.json"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    raw = resp.json()

    companies = []
    for item in raw.values():
        ticker = str(item.get("ticker", "")).strip().upper()
        title = str(item.get("title", "")).strip()
        cik_raw = str(item.get("cik_str", "")).strip()
        if not ticker or not cik_raw:
            continue

        companies.append({
            "ticker": ticker,
            "name": title,
            "cik": cik_raw.zfill(10),  # แปลงเป็น 10 หลัก เช่น 0000320193
            "search_text": f"{ticker} {title}".lower(),
        })

    return companies


if __name__ == "__main__":
    data = fetch_sec_tickers()
    if len(data) < 1000:  # กันข้อมูลผิดปกติหรือขาดหายผิดสังเกต
        raise RuntimeError("Fetched company list looks incomplete; aborting overwrite.")

    output_path = Path(__file__).resolve().parent / "sec_companies.json"
    temp_path = output_path.with_suffix(".json.tmp")

    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    temp_path.replace(output_path)  # แทนที่ไฟล์จริงเมื่อเขียนเสร็จสมบูรณ์แล้วเท่านั้น
    print(f"Updated {len(data)} companies")