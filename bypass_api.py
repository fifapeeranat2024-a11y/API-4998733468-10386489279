import requests
import re
import time
import random

def bypass_logic(target_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'Origin': 'https://loot-link.com',
        'Referer': target_url
    }
    
    try:
        session = requests.Session()
        # ดึง ID ของลิงก์
        link_id = target_url.split('/')[-1]
        
        # --- ขั้นตอนที่ 1: แจ้งเซิร์ฟเวอร์ว่า "ฉันเริ่มดูโฆษณาแล้วนะ" (สำคัญมาก) ---
        # ถ้าไม่แจ้งจุดเริ่ม เซิร์ฟเวอร์จะรู้ว่าเราโกง
        init_endpoint = f"https://loot-link.com/api/v1/links/{link_id}/tick"
        session.post(init_endpoint, headers=headers)
        
        # --- ขั้นตอนที่ 2: รอ (หลอกเซิร์ฟเวอร์) ---
        # เว็บปกติจะบังคับดู 10-15 วินาที เราต้องรอสักนิดเพื่อความเนียน
        time.sleep(random.randint(5, 8)) 
        
        # --- ขั้นตอนที่ 3: ส่งสถานะ Completed พร้อมข้อมูลที่เซิร์ฟเวอร์ต้องการ ---
        api_endpoint = f"https://loot-link.com/api/v1/links/{link_id}/target"
        
        # บางครั้งเซิร์ฟเวอร์ต้องการ 'platform' หรือ 'v' (version)
        payload = {
            "task_status": "completed",
            "timestamp": int(time.time() * 1000)
        }
        
        response = session.put(api_endpoint, headers=headers, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            final_destination = data.get('target', '')
            
            if final_destination:
                # วาร์ปไปหน้าสุดท้าย
                final_page = session.get(final_destination, headers=headers)
                # หา FREE_ ในโค้ดหน้าสุดท้าย
                key_match = re.search(r"FREE_[A-Za-z0-9_\-]+", final_page.text)
                
                if key_match:
                    return f"✅ **ดึงคีย์สำเร็จ:** `{key_match.group(0)}`"
                else:
                    return "❌ เข้าถึงหน้าสุดท้ายได้ แต่หาคำว่า FREE_ ไม่เจอ (อาจเป็นลิ้งค์เสีย)"
        
        # ถ้า 200 ไม่ได้ ลองเช็คว่าติด Error อะไร
        return f"❌ เซิร์ฟเวอร์ยังไม่ยอม (Code: {response.status_code})"

    except Exception as e:
        return f"⚠️ เกิดข้อผิดพลาด: {str(e)}"
        
