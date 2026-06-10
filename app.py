from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# ตัวแปรจำลองสำหรับเก็บข้อมูลใน RAM (เปิดทิ้งไว้ข้อมูลอยู่ รีสตาร์ทโค้ดข้อมูลจะรีเซ็ต)
daily_items = []

@app.route('/')
def index():
    # 1. คำนวณยอดรวมสุทธิทุกครั้งที่หน้าเว็บเปิดขึ้นมา
    total = sum(item['price'] for item in daily_items)
    
    # 2. ส่งทั้งรายการสินค้าและยอดรวมสุทธิข้ามไปให้ไฟล์ HTML แสดงผล
    return render_template('DataAnalysis.html', sales_list=daily_items, total_amount=total)

@app.route('/add_sale', methods=['POST'])
def add_sale():
    # 1. รับค่าที่แม่ค้าพิมพ์กรอกมาจากหน้า HTML เมื่อกี้
    name = request.form.get('product_name')
    price_str = request.form.get('product_price')
    
    if name and price_str:
        # แปลงราคาจากตัวหนังสือให้กลายเป็นตัวเลขเพื่อเอาไปคำนวณสุทธิได้
        price = float(price_str)
        
        # 2. ยัดเข้าลิสต์บันทึกประวัติ
        daily_items.append({'name': name, 'price': price})
    
    # 3. บันทึกเสร็จให้กระโดดกลับไปโหลดหน้าแรกใหม่เพื่ออัปเดตตาราง
    return redirect('/')

if __name__ == '__main__':
    # สั่งเปิด Server จำลองในเครื่อง
    app.run(debug=True, port=8000)