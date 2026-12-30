from sqlalchemy import delete
import random,string,datetime

from app.database import engine,SessionLocal
from app.models.product import Product
from app.models.order import Order
from app.models.inventory import Inventory,Inbound_record,Outbound_record
from app.models.vehicle import Vehicles
from app.models.warehouse import Warehouse

with engine.connect() as connection:
    for table in [Inbound_record,Outbound_record,Inventory,Order,Vehicles,Product,Warehouse,]:
        stmt = delete(table)
        connection.execute(stmt)
        connection.commit()

warehouses = [
    {"name":"shanghai","lat":31.23,"lng":121.47,"capacity":5000},
    {"name":"beijing","lat":39.90,"lng":116.40,"capacity":4000},
    {"name":"guangzhou","lat":23.13,"lng":113.26,"capacity":3500},
]

products = [
    {"sku":"ELE-001","name":"蓝牙耳机","category":"electronic","safety_stock":50},
    {"sku":"ELE-002","name":"充电宝 20000mAh","category":"electronic","safety_stock":30},
    {"sku":"ELE-003","name":"USB-C 数据线","category":"electronic","safety_stock":100},
    {"sku":"ELE-004","name":"无线鼠标","category":"electronic","safety_stock":40},
    {"sku":"ELE-005","name":"机械键盘","category":"electronic","safety_stock":20},
    {"sku":"DAY-001","name":"洗衣液 2L","category":"supplies","safety_stock":60},
    {"sku":"DAY-002","name":"抽纸 24包","category":"supplies","safety_stock":80},
    {"sku":"DAY-003","name":"垃圾袋 50只","category":"supplies","safety_stock":100},
    {"sku":"FOOD-001","name":"坚果混合装 500g","category":"food","safety_stock":40},
    {"sku":"FOOD-002","name":"即溶咖啡 30条","category":"food","safety_stock":50},
    {"sku":"FOOD-003","name":"燕麦片 1kg","category":"food","safety_stock":30},
    {"sku":"CLO-001","name":"纯棉T恤","category":"clothes","safety_stock":25},
    {"sku":"CLO-002","name":"运动短裤","category":"clothes","safety_stock":20},
    {"sku":"OFF-001","name":"A4打印纸 500张","category":"stationery","safety_stock":70},
    {"sku":"OFF-002","name":"签字笔 12支","category":"stationery","safety_stock":90},
]

customer_names = ["alen","alshey","billy","ben","peter","mary","theo","raymond","jerry",
                 "javan","john","desmond","kenneth","nancy","sunny"]

vehicles = [
    {"warehouse_id":1,"capacity":100,"max_orders":5},
    {"warehouse_id":1,"capacity":150,"max_orders":4},
    {"warehouse_id":2,"capacity":120,"max_orders":5},
    {"warehouse_id":2,"capacity":80,"max_orders":6},
    {"warehouse_id":3,"capacity":100,"max_orders":5},
    {"warehouse_id":3,"capacity":200,"max_orders":3},
]

db = SessionLocal()
for warehouse in warehouses:
    new_warehouse = Warehouse(name=warehouse["name"],
                             location_lat=warehouse["lat"],
                             location_lng=warehouse["lng"],
                             capacity=warehouse["capacity"])
    db.add(new_warehouse)
db.commit()

for item in products:
    new_product = Product(sku=item["sku"],
                          name=item["name"],
                          category=item["category"],
                          safety_stock=item["safety_stock"])
    db.add(new_product)
db.commit()

for vehicle in vehicles:
    new_vehicle = Vehicles(warehouse_id=vehicle["warehouse_id"],
                           capacity=vehicle["capacity"],
                           max_orders=vehicle["max_orders"])
    db.add(new_vehicle)
db.commit()

for count_warehouse in range(len(warehouses)):
    under_safe_count = random.randint(3,4)
    count = 0
    selected_product = random.sample(range(1,len(products)+1),random.randint(8,10))
    for product_id in selected_product:
        slot_A = random.choice(string.ascii_letters)
        slot_B = random.randint(1,100)
        slot_C = random.randint(1,100)
        if count < under_safe_count:
            quantity = random.randint(5,15)
            count += 1
        else:
            quantity = random.randint(80,300)
        warehouse_id = count_warehouse + 1
        new_inventory = Inventory(warehouse_id=warehouse_id,
                                  product_id=product_id,
                                  quantity=quantity,
                                  slot_location=str(f"{slot_A}-{slot_B}-{slot_C}"))
        db.add(new_inventory)
db.commit()

for order_count in range(30):
    warehouse_id = random.randint(1,len(warehouses))
    product_id = random.randint(1,len(products))
    customer_name = random.choice(customer_names)
    dest_lat = warehouses[warehouse_id - 1]["lat"] + random.uniform(-0.3,0.3)
    dest_lng = warehouses[warehouse_id - 1]["lng"] + random.uniform(-0.3,0.3)
    quantity = random.randint(5,50)
    status = random.choices(["pending","completed"],[0.8,0.2])[0]

    new_order = Order(warehouse_id=warehouse_id,
                      product_id=product_id,
                      customer_name=customer_name,
                      dest_lat=dest_lat,
                      dest_lng=dest_lng,
                      quantity=quantity,
                      status=status)
    db.add(new_order)
db.commit()

for inbound_count in range(50):
    slot_A = random.choice(string.ascii_letters)
    slot_B = random.randint(1,100)
    slot_C = random.randint(1,100)
    warehouse_id = random.randint(1,len(warehouses))
    product_id = random.randint(1,len(products))
    quantity = random.randint(50,200)
    created_at = datetime.datetime.now() - datetime.timedelta(days=random.randint(0,30))

    new_inbound_record = Inbound_record(warehouse_id=warehouse_id,
                                        product_id=product_id,
                                        quantity=quantity,
                                        slot_location=str(f"{slot_A}-{slot_B}-{slot_C}"),
                                        created_at=created_at)
    db.add(new_inbound_record)
    db.commit()

for outbound_count in range(50):
    warehouse_id = random.randint(1,len(warehouses))
    product_id = random.randint(1,len(products))
    quantity = random.randint(50,200)
    created_at = datetime.datetime.now() - datetime.timedelta(days=random.randint(0,30))

    new_outbound_record = Outbound_record(warehouse_id=warehouse_id,
                                        product_id=product_id,
                                        quantity=quantity,
                                        created_at=created_at)
    db.add(new_outbound_record)
db.commit()

db.close()
