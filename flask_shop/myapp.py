from flask import Flask, render_template, url_for

myapp = Flask(__name__)

products = [
        {"id": 1,
        "name": "Wireless Headphone",
        "price": 2590,
        "description": "หูฟังไร้สาย คุณภาพสูง",
        "image": "image/headphone.png",
        "category": "Accessory",
        "stock": 15,
        "detail": "หูฟังไร้สายพร้อมระบบตัวเสียงรบกวน",
        },
        {"id": 2,
        "name": "Laptop ASUS",
        "price": 25900,
        "description": "โน๊ตบุคสำหรับทำงาน ปริสิทธิภาพสูง",
        "image": "image/notebook.png",
        "category": "Coputer",
        "stock": 20,
        "detail": "โน๊ตบุคสำหรับงานเอกสาร งานกราฟิก และการเรียน",
        },
        {"id": 3,
        "name": "Smart Samsung",
        "price": 18900,
        "description": "สทาร์ทโฟนรุ่นใหม่ คุณภาพสูง",
        "image": "image/smartphone.png",
        "category": "Mobile",
        "stock": 0,
        "detail": "สมาร์ทโฟนหน้าจอคุณภาพสูง เหมาะสำหรับการใช้งานทั่วไป",
        },
        {"id": 4,
        "name": "Smart Watch",
        "price": 3900,
        "description": "นาฬิกาอัจฉริยะ",
        "image": "image/smartwatch.png",
        "category": "Accessory",
        "stock": 12,
        "detail": "นาฬิกาอัจฉริยะสำหรับติดตามกิจกรรมและสุขภาพ",
        },

]




@myapp.route('/')
def first():
    return render_template('index.html',products = products)

@myapp.route('/product/<int:product_id>')
def second(product_id):
    product = next(
        (item for item in products if item['id'] == product_id),
        None
    )

    if product is None:
        return "ไม่พบสินค้า", 404

    return render_template('detail.html', product=product)

if __name__ == '__main__' :
    myapp.run(debug=True)
