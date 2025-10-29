import time, random, requests, datetime

BASE = "http://127.0.0.1:5000/api/ingest"
# 请先在“管理→传感器”里创建三个SN：CO2-1、TEMP-1、HUMI-1，类型分别 co2/temp/humi
def push(sn, t, v):
    requests.post(BASE, json={"sn": sn, "type": t,  "value": v})

if __name__ == "__main__":
    while True:
        co2  = random.randint(500, 2000)
        temp = round(random.uniform(20, 30), 1)
        humi = round(random.uniform(40, 70), 1)
        push("CO2-1","co2",co2); push("TEMP-1","temp",temp); push("HUMI-1","humi",humi)
        print("sent", co2, temp, humi)
        time.sleep(10)
