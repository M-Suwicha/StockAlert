import yfinance as yf
import smtplib
import ssl
from email.message import EmailMessage
from datetime import datetime

# ===============================================
EMAIL_SENDER = "Your@gmail.com"
EMAIL_PASSWORD = "Your app password(Google)"
EMAIL_RECEIVER = "Your@gmail.com"

STOCK_SYMBOL = "TSLA" 
TARGET_PRICE = 00.00 # Price Target in .00   
# ===============================================

def get_current_price(symbol):
    """ดึงราคาหุ้นล่าสุด"""
    try:
        ticker = yf.Ticker(symbol)
        todays_data = ticker.history(period='1d')
        current_price = todays_data['Close'].iloc[0]
        return round(current_price, 2)
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการดึงข้อมูล: {e}")
        return None

def send_email_alert(symbol, current_price, target_price):
    """ส่งอีเมลแจ้งเตือนผ่าน Gmail SMTP แบบปลอดภัย"""
    subject = f"🚨 แจ้งเตือนหุ้น {symbol} ถึงราคาเป้าหมายแล้ว!"
    body = f"""
    สวัสดี,
    
    ระบบตรวจพบว่าราคาหุ้น {symbol} ได้ลงมาถึงระดับที่คุณสนใจแล้ว
    
    ราคาปัจจุบัน: ${current_price}
    ราคาเป้าหมายของคุณ: ${target_price}
    เวลาที่ตรวจพบ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    โปรดตรวจสอบพอร์ตการลงทุนของคุณ
    """

    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER

    context = ssl.create_default_context()
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as server:
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.send_message(msg)
        print(f"✅ ส่งอีเมลแจ้งเตือนสำเร็จ! (ราคา: {current_price})")
    except Exception as e:
        print(f"❌ ไม่สามารถส่งอีเมลได้: {e}")

def main():
    print(f"กำลังตรวจสอบราคาหุ้น {STOCK_SYMBOL}...")
    current_price = get_current_price(STOCK_SYMBOL)
    
    if current_price is not None:
        print(f"ราคาปัจจุบัน: {current_price} | ราคาเป้าหมาย: {TARGET_PRICE}")
        
        if current_price <= TARGET_PRICE:
            send_email_alert(STOCK_SYMBOL, current_price, TARGET_PRICE)
        else:
            print("ราคายังไม่ถึงเป้าหมาย ระบบจะยังไม่แจ้งเตือน")

if __name__ == "__main__":
    main()