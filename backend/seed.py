import models, auth, database
from database import SessionLocal
import datetime

def seed_data():
    db = SessionLocal()
    try:
        # ─── 1. 用户 ────────────────────────────────────────────────
        users_data = [
            dict(username="admin",    hashed_password=auth.get_password_hash("123456"),
                 full_name="赵晓明", role="管理员",   department="管理层",      contact="139-0001-0001"),
            dict(username="finance1", hashed_password=auth.get_password_hash("123456"),
                 full_name="李慧敏", role="财务",     department="财务部",      contact="139-0002-0002"),
            dict(username="analyst1", hashed_password=auth.get_password_hash("123456"),
                 full_name="王建国", role="分析师",   department="数据分析部",  contact="139-0003-0003"),
            dict(username="finance2", hashed_password=auth.get_password_hash("123456"),
                 full_name="陈晓红", role="财务",     department="财务部",      contact="139-0004-0004"),
            dict(username="analyst2", hashed_password=auth.get_password_hash("123456"),
                 full_name="刘洋",   role="分析师",   department="数据分析部",  contact="139-0005-0005"),
        ]
        for u in users_data:
            if not db.query(models.User).filter(models.User.username == u["username"]).first():
                db.add(models.User(**u))

        # ─── 2. 客户 ────────────────────────────────────────────────
        customers_data = [
            dict(name="腾讯科技（深圳）有限公司",     industry="互联网",   contact_person="张伟",  region="华南"),
            dict(name="华为技术有限公司",            industry="通信设备", contact_person="李娜",  region="华南"),
            dict(name="阿里巴巴（中国）网络技术有限公司", industry="电子商务", contact_person="王芳",  region="华东"),
            dict(name="字节跳动有限公司",            industry="互联网",   contact_person="刘强",  region="华北"),
            dict(name="中国工商银行股份有限公司",     industry="金融银行", contact_person="陈磊",  region="华北"),
            dict(name="中国平安保险集团",            industry="保险金融", contact_person="孙静",  region="华南"),
            dict(name="美的集团股份有限公司",         industry="智能制造", contact_person="赵勇",  region="华南"),
            dict(name="比亚迪股份有限公司",           industry="新能源汽车",contact_person="吴敏",  region="华南"),
        ]
        for c in customers_data:
            if not db.query(models.Customer).filter(models.Customer.name == c["name"]).first():
                db.add(models.Customer(**c))

        # ─── 3. 服务项目 ─────────────────────────────────────────────
        projects_data = [
            dict(name="云服务器运维托管",     category="运维",   billing_type="按月"),
            dict(name="ERP系统架构咨询",     category="咨询",   billing_type="总包"),
            dict(name="定制化业务模块开发",   category="开发",   billing_type="按次"),
            dict(name="数据安全等保测评",     category="安全",   billing_type="按年"),
            dict(name="大数据分析平台搭建",   category="开发",   billing_type="总包"),
            dict(name="移动端APP开发",       category="开发",   billing_type="按次"),
            dict(name="网络安全渗透测试",     category="安全",   billing_type="按次"),
            dict(name="IT人员驻场技术支持",   category="运维",   billing_type="按月"),
        ]
        for p in projects_data:
            if not db.query(models.ServiceProject).filter(models.ServiceProject.name == p["name"]).first():
                db.add(models.ServiceProject(**p))

        db.commit()

        # ─── 4. 费用记录（仅在首次时注入，支持幂等） ─────────────────
        if db.query(models.ServiceFeeRecord).count() > 0:
            print("费用记录已存在，跳过注入。")
            return

        def get_c(name):
            return db.query(models.Customer).filter(models.Customer.name == name).first()

        def get_p(name):
            return db.query(models.ServiceProject).filter(models.ServiceProject.name == name).first()

        D = datetime.datetime

        records = [
            # ── 腾讯科技 ──
            dict(customer=get_c("腾讯科技（深圳）有限公司"), project=get_p("云服务器运维托管"),
                 amount=38000.0,  billing_date=D(2025, 1,  8),  status="已确认", remark="1月云服务月度结算"),
            dict(customer=get_c("腾讯科技（深圳）有限公司"), project=get_p("云服务器运维托管"),
                 amount=38000.0,  billing_date=D(2025, 2, 10),  status="已确认", remark="2月云服务月度结算"),
            dict(customer=get_c("腾讯科技（深圳）有限公司"), project=get_p("定制化业务模块开发"),
                 amount=120000.0, billing_date=D(2025, 3, 15),  status="已确认", remark="直播业务模块开发完结款"),
            dict(customer=get_c("腾讯科技（深圳）有限公司"), project=get_p("云服务器运维托管"),
                 amount=38000.0,  billing_date=D(2025, 4, 10),  status="待支付", remark="4月云服务月度结算"),

            # ── 华为 ──
            dict(customer=get_c("华为技术有限公司"), project=get_p("大数据分析平台搭建"),
                 amount=350000.0, billing_date=D(2025, 1, 20), status="已确认", remark="鸿蒙数据分析平台首付款"),
            dict(customer=get_c("华为技术有限公司"), project=get_p("ERP系统架构咨询"),
                 amount=80000.0,  billing_date=D(2025, 2, 18), status="已确认", remark="供应链ERP架构咨询"),
            dict(customer=get_c("华为技术有限公司"), project=get_p("大数据分析平台搭建"),
                 amount=350000.0, billing_date=D(2025, 5, 10), status="已确认", remark="平台交付尾款"),

            # ── 阿里巴巴 ──
            dict(customer=get_c("阿里巴巴（中国）网络技术有限公司"), project=get_p("数据安全等保测评"),
                 amount=68000.0,  billing_date=D(2025, 1, 25), status="已确认", remark="电商平台等保三级测评"),
            dict(customer=get_c("阿里巴巴（中国）网络技术有限公司"), project=get_p("移动端APP开发"),
                 amount=200000.0, billing_date=D(2025, 3, 20), status="已确认", remark="淘特商家端APP开发"),
            dict(customer=get_c("阿里巴巴（中国）网络技术有限公司"), project=get_p("IT人员驻场技术支持"),
                 amount=45000.0,  billing_date=D(2025, 6,  5), status="待支付", remark="6月驻场支持费"),

            # ── 字节跳动 ──
            dict(customer=get_c("字节跳动有限公司"), project=get_p("移动端APP开发"),
                 amount=280000.0, billing_date=D(2025, 2, 28), status="已确认", remark="飞书插件APP开发"),
            dict(customer=get_c("字节跳动有限公司"), project=get_p("网络安全渗透测试"),
                 amount=55000.0,  billing_date=D(2025, 4, 15), status="已确认", remark="核心系统渗透测试"),
            dict(customer=get_c("字节跳动有限公司"), project=get_p("IT人员驻场技术支持"),
                 amount=45000.0,  billing_date=D(2025, 5, 20), status="已作废", remark="驻场合同终止作废"),

            # ── 工商银行 ──
            dict(customer=get_c("中国工商银行股份有限公司"), project=get_p("数据安全等保测评"),
                 amount=120000.0, billing_date=D(2025, 3,  5), status="已确认", remark="银行核心系统等保四级测评"),
            dict(customer=get_c("中国工商银行股份有限公司"), project=get_p("ERP系统架构咨询"),
                 amount=150000.0, billing_date=D(2025, 4, 20), status="已确认", remark="数字化转型架构咨询"),
            dict(customer=get_c("中国工商银行股份有限公司"), project=get_p("IT人员驻场技术支持"),
                 amount=65000.0,  billing_date=D(2025, 6, 10), status="已确认", remark="6月银行IT驻场支持"),

            # ── 中国平安 ──
            dict(customer=get_c("中国平安保险集团"), project=get_p("大数据分析平台搭建"),
                 amount=420000.0, billing_date=D(2025, 2, 15), status="已确认", remark="保险风控大数据平台"),
            dict(customer=get_c("中国平安保险集团"), project=get_p("移动端APP开发"),
                 amount=180000.0, billing_date=D(2025, 5, 25), status="待支付", remark="平安好车主APP迭代"),

            # ── 美的集团 ──
            dict(customer=get_c("美的集团股份有限公司"), project=get_p("定制化业务模块开发"),
                 amount=95000.0,  billing_date=D(2025, 3, 28), status="已确认", remark="智能家居控制模块"),
            dict(customer=get_c("美的集团股份有限公司"), project=get_p("云服务器运维托管"),
                 amount=22000.0,  billing_date=D(2025, 4, 30), status="已确认", remark="工厂IoT云服务器托管"),
            dict(customer=get_c("美的集团股份有限公司"), project=get_p("云服务器运维托管"),
                 amount=22000.0,  billing_date=D(2025, 6,  1), status="已确认", remark="6月IoT云服务结算"),

            # ── 比亚迪 ──
            dict(customer=get_c("比亚迪股份有限公司"), project=get_p("大数据分析平台搭建"),
                 amount=500000.0, billing_date=D(2025, 1, 30), status="已确认", remark="新能源车联网数据分析平台"),
            dict(customer=get_c("比亚迪股份有限公司"), project=get_p("网络安全渗透测试"),
                 amount=78000.0,  billing_date=D(2025, 3, 10), status="已确认", remark="智能驾驶系统安全测试"),
            dict(customer=get_c("比亚迪股份有限公司"), project=get_p("ERP系统架构咨询"),
                 amount=200000.0, billing_date=D(2025, 6, 20), status="待支付", remark="供应链数字化ERP咨询"),
        ]

        for r in records:
            c = r.pop("customer")
            p = r.pop("project")
            if c and p:
                db.add(models.ServiceFeeRecord(
                    project_id=p.id,
                    customer_id=c.id,
                    **r
                ))

        db.commit()
        print("✅ 演示数据注入完成，共注入费用记录", len(records), "条。")

    except Exception as e:
        print(f"❌ 数据注入失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
