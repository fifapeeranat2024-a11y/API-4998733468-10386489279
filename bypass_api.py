import requests
import re
import time

def bypass_lootlabs(target_url):
    # 1. เตรียม Header เพื่อปลอมตัวว่าเป็นเบราว์เซอร์จริง (เกลี้ยกล่อมขั้นแรก)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Referer': 'https://loot-link.com/',
        'Accept': 'application/json'
    }

    try:
        # 2. เริ่มต้นคุยกับเซิร์ฟเวอร์เพื่อขอ "Session"
        # เราจะไม่โหลดรูปภาพ แต่เราจะขอข้อมูลดิบ (JSON)
        session = requests.Session()
        
        # ค้นหา ID ของลิงก์จาก URL
        link_id = target_url.split('/')[-1]
        
        # 3. ส่งคำขอแบบ "ขอร้องพิเศษ" (Emulate Task Completion)
        # นี่คือจุดที่คนใน GitHub เขาแกะกัน คือการส่ง POST ไปหา API หลังบ้าน
        api_endpoint = f"https://loot-link.com/api/v1/links/{link_id}/target"
        
        # หลอกเซิร์ฟเวอร์ว่าเราดูโฆษณาจบแล้ว
        response = session.put(api_endpoint, headers=headers, json={"task_status": "completed"})
        
        if response.status_code == 200:
            data = response.json()
            # 4. เมื่อเซิร์ฟเวอร์อนุญาต (Success) มันจะส่ง URL ปลายทางมาให้
            final_url = data.get('target', '')
            
            if final_url:
                # 5. เข้าไปที่หน้าสุดท้ายเพื่อดึง Value ที่มีคำว่า FREE_
                final_page = session.get(final_url, headers=headers)
                key_match = re.search(r"FREE_[A-Za-z0-9_\-]+", final_page.text)
                
                if key_match:
                    return {"status": "success", "key": key_match.group(0)}
        
        return {"status": "failed", "reason": "เซิร์ฟเวอร์ปฏิเสธการเข้าถึง"}

    except Exception as e:
        return {"status": "error", "message": str(e)}

# ตัวอย่างวิธีเรียกใช้
# result = bypass_lootlabs("ลิงก์ที่ได้จาก LootLabs")
# print(result)
