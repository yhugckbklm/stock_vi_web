import os
import resend

resend.api_key = os.getenv("resend_api_key")  # ใส่ API Key ของคุณ

r = resend.Emails.send({
    "from": "onboarding@resend.dev",
    "to": ["nihilis44@gmail.com"],  # ต้องเป็นอีเมลเดียวกับที่สมัคร Resend
    "subject": "ทดสอบระบบแจ้งเตือนหุ้น",
    "html": "<p>ระบบส่งอีเมลทำงานได้แล้ว!</p>"
})

print(r)