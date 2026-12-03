import pandas as pd
from edgar import Company, set_identity

# 1. ระบุตัวตนตามกฎของ SEC (ต้องใส่เป็น string และมีรูปแบบ Name Email)
set_identity("dcf nihilis44@gmail.com")


def get_payout_ratio(ticker: str) -> str:
  company = Company(ticker)
  financials = company.get_financials()

  # ดึงกำไรสุทธิ
  net_income = financials.get_net_income()
  if not net_income:
    return f"{ticker}: ไม่พบกำไรสุทธิ"

  # ดึงงบกระแสเงินสด (ใช้ cashflow_statement ไม่มี _ คั่นกลาง)
  cash_flow = financials.cash_flow_statement()
  df = cash_flow.to_dataframe()

  # กรองหาบรรทัดการจ่ายเงินปันผล (เช็กทั้งคอลัมน์ concept และ label)
  cond = pd.Series(False, index=df.index)
  if "concept" in df.columns:
    cond |= df["concept"].str.contains(
        "PaymentsOfDividends", case=False, na=False
    )
  if "label" in df.columns:
    cond |= df["label"].str.contains("Dividends paid", case=False, na=False)

  div_df = df[cond]

  if div_df.empty:
    return f"{ticker}: ไม่พบรายการจ่ายปันผล (0.00%)"

  # หาคอลัมน์ที่เป็นตัวเลขงวดล่าสุด (ตัดคอลัมน์ metadata ออก)
  ignore_cols = {"concept", "label", "standard_concept", "level", "abstract"}
  value_cols = [c for c in div_df.columns if c not in ignore_cols]

  # ดึงค่าตัวเลขแรกที่ไม่ใช่ NaN ในแถวแรกที่เจอ
  row_values = pd.to_numeric(div_df[value_cols].iloc[0], errors="coerce").dropna()
  if row_values.empty:
    return f"{ticker}: ไม่พบตัวเลขเงินปันผล"

  dividends_paid = abs(float(row_values.iloc[0]))
  payout_ratio = (dividends_paid / float(net_income)) * 100
  return f"{ticker}: Payout Ratio = {payout_ratio:.2f}%"


print(get_payout_ratio("KO"))
print(get_payout_ratio("JNJ"))
print(get_payout_ratio("AAPL"))

def calculate_roe(ticker: str):
    company = Company(ticker)
    financials = company.get_financials()   
    net_income = financials.get_net_income()
    equity = financials.get_stockholders_equity()

  # คำนวณ ROE (%)
    roe = (net_income / equity) * 100 if (net_income and equity) else None
    return roe

print(f"ROE for KO: {calculate_roe('KO'):.2f}%")
print(f"ROE for JNJ: {calculate_roe('JNJ'):.2f}%")
print(f"ROE for AAPL: {calculate_roe('AAPL'):.2f}%")