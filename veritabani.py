from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable


class DatabaseManager:
    """Persistent SQLite store for the SIZCAR desktop app."""

    ITERATIONS = 240_000
    IDENTITY_NO_LENGTH = 11
    LICENSE_NO_LENGTH = 6
    DEMO_IDENTITY_NO = "11111111111"
    DEMO_LICENSE_NO = "123456"
    DEMO_CUSTOMER_NAME = "Demo Müşteri"
    DEMO_CUSTOMER_EMAIL = "demo@sizcar.local"
    LEGACY_DEMO_CUSTOMER_EMAIL = "emre@sizcar.local"
    DEFAULT_AVATAR_FILENAME = "user_avatar_1777911166889.png"

    def __init__(self, db_path: str | Path = "sizcar.sqlite3", assets_dir: str | Path = "assets") -> None:
        self.db_path = Path(db_path)
        self.assets_dir = Path(assets_dir)

    def connect(self) -> sqlite3.Connection:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def initialize(self) -> None:
        with self.connect() as con:
            self._create_schema(con)
            self._seed(con)

    def _create_schema(self, con: sqlite3.Connection) -> None:
        con.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'customer',
                status TEXT NOT NULL DEFAULT 'active',
                member_status TEXT NOT NULL DEFAULT 'Standart Member',
                phone TEXT DEFAULT '',
                address TEXT DEFAULT '',
                identity_no TEXT DEFAULT '',
                license_no TEXT DEFAULT '',
                avatar_filename TEXT NOT NULL DEFAULT 'user_avatar_1777911166889.png',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                model TEXT NOT NULL,
                category TEXT NOT NULL,
                year INTEGER NOT NULL,
                transmission TEXT NOT NULL,
                fuel TEXT NOT NULL,
                seats INTEGER NOT NULL,
                daily_price INTEGER NOT NULL,
                rating REAL NOT NULL DEFAULT 4.9,
                image_filename TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Musait',
                top_speed TEXT NOT NULL DEFAULT '300+ km/s',
                acceleration TEXT NOT NULL DEFAULT '4.0s',
                engine TEXT NOT NULL DEFAULT 'V8 Cift Turbo',
                featured INTEGER NOT NULL DEFAULT 0,
                active INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                car_id INTEGER NOT NULL REFERENCES cars(id) ON DELETE RESTRICT,
                pickup_date TEXT NOT NULL,
                pickup_time TEXT NOT NULL DEFAULT '10:00',
                dropoff_date TEXT NOT NULL,
                dropoff_time TEXT NOT NULL DEFAULT '10:00',
                location TEXT NOT NULL,
                days INTEGER NOT NULL,
                extras_total INTEGER NOT NULL DEFAULT 0,
                discount_amount INTEGER NOT NULL DEFAULT 0,
                campaign_id INTEGER,
                total_amount INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'Onaylandi',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS campaigns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                target TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'Tum Araclar',
                discount_percent INTEGER NOT NULL DEFAULT 0,
                code TEXT NOT NULL,
                active INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                message TEXT NOT NULL,
                type TEXT NOT NULL DEFAULT 'info',
                is_read INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS support_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                sender TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS payment_methods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                card_type TEXT NOT NULL,
                masked_number TEXT NOT NULL,
                expiry TEXT NOT NULL,
                is_default INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                status TEXT NOT NULL,
                detail TEXT NOT NULL
            );
            """
        )
        self._ensure_column(con, "users", "identity_no", "TEXT DEFAULT ''")
        self._ensure_column(con, "users", "license_no", "TEXT DEFAULT ''")
        self._ensure_column(
            con,
            "users",
            "avatar_filename",
            "TEXT NOT NULL DEFAULT 'user_avatar_1777911166889.png'",
        )
        self._ensure_column(con, "reservations", "pickup_time", "TEXT NOT NULL DEFAULT '10:00'")
        self._ensure_column(con, "reservations", "dropoff_time", "TEXT NOT NULL DEFAULT '10:00'")
        self._ensure_column(con, "reservations", "discount_amount", "INTEGER NOT NULL DEFAULT 0")
        self._ensure_column(con, "reservations", "campaign_id", "INTEGER")
        self._ensure_column(con, "campaigns", "category", "TEXT NOT NULL DEFAULT 'Tum Araclar'")
        self._ensure_column(con, "campaigns", "discount_percent", "INTEGER NOT NULL DEFAULT 0")
        self._ensure_column(con, "campaigns", "starts_at", "TEXT NOT NULL DEFAULT ''")
        self._ensure_column(con, "campaigns", "ends_at", "TEXT NOT NULL DEFAULT ''")
        today = date.today()
        con.execute("UPDATE campaigns SET starts_at = ? WHERE starts_at = '' OR starts_at IS NULL", (today.isoformat(),))
        con.execute(
            "UPDATE campaigns SET ends_at = ? WHERE ends_at = '' OR ends_at IS NULL",
            ((today + timedelta(days=30)).isoformat(),),
        )
        con.execute("UPDATE users SET identity_no = ? WHERE identity_no = '10000000146'", (self.DEMO_IDENTITY_NO,))
        con.execute("UPDATE users SET license_no = ? WHERE license_no = 'B-34-2026-7788'", (self.DEMO_LICENSE_NO,))
        legacy_demo = con.execute(
            "SELECT id FROM users WHERE email = ?",
            (self.LEGACY_DEMO_CUSTOMER_EMAIL,),
        ).fetchone()
        current_demo = con.execute("SELECT id FROM users WHERE email = ?", (self.DEMO_CUSTOMER_EMAIL,)).fetchone()
        if legacy_demo and not current_demo:
            con.execute(
                "UPDATE users SET email = ?, full_name = ? WHERE id = ?",
                (self.DEMO_CUSTOMER_EMAIL, self.DEMO_CUSTOMER_NAME, int(legacy_demo["id"])),
            )
        con.execute(
            "UPDATE users SET full_name = ? WHERE email = ?",
            (self.DEMO_CUSTOMER_NAME, self.DEMO_CUSTOMER_EMAIL),
        )
        con.execute(
            """
            UPDATE documents
            SET detail = ?
            WHERE title = 'Surucu Belgesi' AND detail = 'Belge No: B-34-2026-7788'
            """,
            (f"Belge No: {self.DEMO_LICENSE_NO}",),
        )

    @staticmethod
    def _ensure_column(con: sqlite3.Connection, table: str, column: str, definition: str) -> None:
        columns = {row["name"] for row in con.execute(f"PRAGMA table_info({table})").fetchall()}
        if column not in columns:
            con.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")

    def _seed(self, con: sqlite3.Connection) -> None:
        now = self._now()
        user_count = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count == 0:
            con.executemany(
                """
                INSERT INTO users
                (full_name, email, password_hash, role, status, member_status, phone, address, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        "Sistem Yoneticisi",
                        "admin@sizcar.local",
                        self.hash_password("Admin123"),
                        "admin",
                        "active",
                        "Super Admin",
                        "",
                        "",
                        now,
                    ),
                    (
                        self.DEMO_CUSTOMER_NAME,
                        self.DEMO_CUSTOMER_EMAIL,
                        self.hash_password("Demo1234"),
                        "elite",
                        "active",
                        "Elite Member",
                        "+90 555 123 4567",
                        "Levent, Besiktas / Istanbul",
                        now,
                    ),
                ],
            )

        car_count = con.execute("SELECT COUNT(*) FROM cars").fetchone()[0]
        if car_count == 0:
            con.executemany(
                """
                INSERT INTO cars
                (brand, model, category, year, transmission, fuel, seats, daily_price, rating, image_filename,
                 status, top_speed, acceleration, engine, featured, active, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                """,
                [
                    ("SIZCAR MOTORS", "Phantom R Coupe", "Super Sport", 2025, "Otomatik", "Hibrit", 2, 25000, 4.9, "luxury_sports_car_1777911121566.png", "Musait", "320 km/s", "2.9s", "V8 Cift Turbo", 1, now),
                    ("ATLAS AUTOMOTIVE", "Atlas Titan V8", "Luks SUV", 2026, "Otomatik", "Benzin", 5, 15000, 4.8, "luxury_suv_1777911137817.png", "Kirada", "250 km/s", "4.5s", "V8 Benzin", 1, now),
                    ("VOLTARA", "Voltara E-Type", "Executive Sedan", 2024, "Otomatik", "Elektrik", 4, 10000, 5.0, "luxury_electric_car_1777911152636.png", "Musait", "300 km/s", "3.0s", "Tam Elektrik", 1, now),
                    ("MERCEDES-BENZ", "G-Class AMG", "Luks SUV", 2025, "Otomatik", "Benzin", 5, 22000, 4.9, "luxury_g_class_1777931758326.png", "Musait", "250 km/s", "4.0s", "V8 Cift Turbo", 1, now),
                    ("PORSCHE", "911 Turbo S", "Super Sport", 2026, "Otomatik", "Benzin", 2, 30000, 5.0, "luxury_911_1777931771042.png", "Musait", "330 km/s", "2.7s", "Boxer Turbo", 1, now),
                    ("PORSCHE", "Taycan Cross", "Elektrik", 2025, "Otomatik", "Elektrik", 4, 18000, 4.9, "luxury_taycan_1777931784807.png", "Musait", "300 km/s", "3.0s", "Tam Elektrik", 1, now),
                ],
            )

        demo_customer = con.execute("SELECT id FROM users WHERE email = ?", (self.DEMO_CUSTOMER_EMAIL,)).fetchone()
        if demo_customer:
            user_id = int(demo_customer["id"])
            con.execute(
                """
                UPDATE users
                SET
                    identity_no = CASE WHEN TRIM(COALESCE(identity_no, '')) = '' THEN '11111111111' ELSE identity_no END,
                    license_no = CASE WHEN TRIM(COALESCE(license_no, '')) = '' THEN '123456' ELSE license_no END
                WHERE id = ?
                """,
                (user_id,),
            )
            if con.execute("SELECT COUNT(*) FROM reservations WHERE user_id = ?", (user_id,)).fetchone()[0] == 0:
                atlas = con.execute("SELECT id FROM cars WHERE model = ?", ("Atlas Titan V8",)).fetchone()
                phantom = con.execute("SELECT id FROM cars WHERE model = ?", ("Phantom R Coupe",)).fetchone()
                voltara = con.execute("SELECT id FROM cars WHERE model = ?", ("Voltara E-Type",)).fetchone()
                con.executemany(
                    """
                    INSERT INTO reservations
                    (user_id, car_id, pickup_date, dropoff_date, location, days, extras_total, total_amount, status, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (user_id, atlas["id"], "2026-05-02", "2026-05-06", "Sizcar Ana Merkez (Istanbul)", 4, 0, 60000, "Aktif", now),
                        (user_id, phantom["id"], "2026-04-15", "2026-04-18", "Istanbul", 3, 0, 37500, "Tamamlandi", now),
                        (user_id, voltara["id"], "2026-03-01", "2026-03-05", "Istanbul", 4, 0, 40000, "Tamamlandi", now),
                    ],
                )

            if con.execute("SELECT COUNT(*) FROM campaigns").fetchone()[0] == 0:
                today = date.today()
                start = today.isoformat()
                end_weekend = (today + timedelta(days=3)).isoformat()
                end_month = (today + timedelta(days=30)).isoformat()
                con.executemany(
                    """
                    INSERT INTO campaigns
                    (title, description, target, category, discount_percent, code, active, starts_at, ends_at, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?)
                    """,
                    [
                        ("Spor Araclarda %20 Indirim", "Bu haftasonu Phantom R kiralayin, %20 avantajdan yararlanin.", "Elite Uyeler", "Super Sport", 20, "SZC-2026", start, end_weekend, now),
                        ("Ucretsiz Havalimani Transferi", "7 gun ve uzeri kiralamalarda VIP havalimani transferi bizden.", "Tum Musteriler", "Tum Araclar", 0, "VIP-AIR", start, end_month, now),
                        ("Elite Upgrade", "Bu ayki ilk SUV kiralamanizda ust segmente ucretsiz gecis yapin.", "Elite Uyeler", "Luks SUV", 15, "ELITE-UP", start, end_month, now),
                    ],
                )
            else:
                con.execute(
                    "UPDATE campaigns SET category = 'Super Sport', discount_percent = 20 "
                    "WHERE title LIKE 'Spor%' AND discount_percent = 0"
                )
                con.execute(
                    "UPDATE campaigns SET category = 'Luks SUV', discount_percent = 15 "
                    "WHERE title LIKE 'Elite Upgrade%' AND discount_percent = 0"
                )

            if con.execute("SELECT COUNT(*) FROM notifications WHERE user_id = ?", (user_id,)).fetchone()[0] == 0:
                con.executemany(
                    """
                    INSERT INTO notifications (user_id, title, message, type, is_read, created_at)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (user_id, "Rezervasyon onaylandi", "Rezervasyonunuz onaylandi: Phantom R Coupe", "success", 0, now),
                        (user_id, "Elite indirimi", "Hafta sonu Elite indiriminiz tanimlandi.", "info", 0, now),
                        (user_id, "Teslimat", "Atlas Titan teslim edildi.", "info", 1, now),
                    ],
                )

            if con.execute("SELECT COUNT(*) FROM payment_methods WHERE user_id = ?", (user_id,)).fetchone()[0] == 0:
                con.executemany(
                    "INSERT INTO payment_methods (user_id, card_type, masked_number, expiry, is_default) VALUES (?, ?, ?, ?, ?)",
                    [
                        (user_id, "Mastercard", "**** **** **** 4242", "09/28", 1),
                        (user_id, "Visa", "**** **** **** 1881", "11/26", 0),
                    ],
                )

            if con.execute("SELECT COUNT(*) FROM documents WHERE user_id = ?", (user_id,)).fetchone()[0] == 0:
                self._create_default_documents(con, user_id, verified=True)

    @staticmethod
    def _create_default_documents(con: sqlite3.Connection, user_id: int, verified: bool = False) -> None:
        if verified:
            documents = [
                (user_id, "Surucu Belgesi", "Dogrulandi", "Gecerlilik: 2030"),
                (user_id, "TC Kimlik Karti", "Dogrulandi", "Dogrulandi"),
                (user_id, "Adres Kaydi", "Inceleniyor", "Ikametgah inceleniyor"),
            ]
        else:
            documents = [
                (user_id, "Surucu Belgesi", "Bekliyor", "Ehliyet belge numarasi bekleniyor"),
                (user_id, "TC Kimlik Karti", "Bekliyor", "TC kimlik numarasi bekleniyor"),
                (user_id, "Adres Kaydi", "Inceleniyor", "Ikametgah inceleniyor"),
            ]
        con.executemany("INSERT INTO documents (user_id, title, status, detail) VALUES (?, ?, ?, ?)", documents)

    @classmethod
    def hash_password(cls, password: str) -> str:
        salt = os.urandom(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, cls.ITERATIONS)
        return f"pbkdf2_sha256${cls.ITERATIONS}${salt.hex()}${digest.hex()}"

    @staticmethod
    def verify_password(password: str, stored_hash: str) -> bool:
        try:
            algo, iterations, salt_hex, digest_hex = stored_hash.split("$", 3)
            if algo != "pbkdf2_sha256":
                return False
            salt = bytes.fromhex(salt_hex)
            expected = bytes.fromhex(digest_hex)
            actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, int(iterations))
            return hmac.compare_digest(actual, expected)
        except (ValueError, TypeError):
            return False

    def authenticate_credentials(self, email: str, password: str) -> dict[str, Any] | None:
        with self.connect() as con:
            row = con.execute("SELECT * FROM users WHERE email = ? AND status = 'active'", (email.strip(),)).fetchone()
        if not row or not self.verify_password(password, row["password_hash"]):
            return None
        return self._row(row)

    def authenticate_user(self, email: str, password: str, login_role: str = "customer") -> dict[str, Any] | None:
        user = self.authenticate_credentials(email, password)
        if not user:
            return None
        if login_role == "admin" and user["role"] != "admin":
            return None
        if login_role != "admin" and user["role"] == "admin":
            return None
        return user

    def register_user(self, full_name: str, email: str, password: str) -> int | None:
        if not full_name.strip() or not email.strip() or len(password) < 8:
            return None
        try:
            with self.connect() as con:
                cur = con.execute(
                    """
                    INSERT INTO users (full_name, email, password_hash, role, status, member_status, created_at)
                    VALUES (?, ?, ?, 'customer', 'active', 'Standart Member', ?)
                    """,
                    (full_name.strip(), email.strip(), self.hash_password(password), self._now()),
                )
                user_id = int(cur.lastrowid)
                self._create_default_documents(con, user_id)
                return user_id
        except sqlite3.IntegrityError:
            return None

    def get_user(self, user_id: int) -> dict[str, Any] | None:
        with self.connect() as con:
            row = con.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
            return self._row(row)

    def list_users(self) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(con.execute("SELECT * FROM users ORDER BY role = 'admin' DESC, full_name").fetchall())

    def list_manageable_users(self, current_admin_id: int) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(
                con.execute(
                    "SELECT * FROM users WHERE id != ? ORDER BY role = 'admin' DESC, full_name",
                    (current_admin_id,),
                ).fetchall()
            )

    def update_user_role(self, user_id: int, role: str, notify: bool = False) -> None:
        if role not in {"customer", "elite", "admin"}:
            raise ValueError("INVALID_ROLE")
        member = "Elite Member" if role == "elite" else ("Super Admin" if role == "admin" else "Standart Member")
        with self.connect() as con:
            con.execute("UPDATE users SET role = ?, member_status = ? WHERE id = ?", (role, member, user_id))
            if notify:
                self._add_notification_with_connection(
                    con,
                    user_id,
                    "Uyelik yetkiniz guncellendi",
                    f"Hesabiniz {member} olarak guncellendi.",
                    "success",
                )

    def update_user_status(self, user_id: int, status: str, notify: bool = False) -> None:
        if status not in {"active", "inactive"}:
            raise ValueError("INVALID_STATUS")
        with self.connect() as con:
            con.execute("UPDATE users SET status = ? WHERE id = ?", (status, user_id))
            if notify:
                message = (
                    "Hesabiniz yeniden aktif hale getirildi."
                    if status == "active"
                    else "Hesabiniz yonetici tarafindan pasif duruma alindi."
                )
                self._add_notification_with_connection(con, user_id, "Hesap durumu guncellendi", message, "info")

    def update_profile(self, user_id: int, full_name: str, phone: str, address: str) -> None:
        with self.connect() as con:
            con.execute(
                "UPDATE users SET full_name = ?, phone = ?, address = ? WHERE id = ?",
                (full_name.strip(), phone.strip(), address.strip(), user_id),
            )

    def update_user_avatar(self, user_id: int, avatar_filename: str) -> None:
        with self.connect() as con:
            con.execute(
                "UPDATE users SET avatar_filename = ? WHERE id = ?",
                (avatar_filename.strip() or self.DEFAULT_AVATAR_FILENAME, user_id),
            )

    def update_user_documents(self, user_id: int, identity_no: str, license_no: str) -> bool:
        clean_identity = identity_no.strip()
        clean_license = license_no.strip()
        if not self.is_valid_identity_no(clean_identity) or not self.is_valid_license_no(clean_license):
            return False
        with self.connect() as con:
            current = con.execute("SELECT identity_no, license_no FROM users WHERE id = ?", (user_id,)).fetchone()
            if current is None:
                return False
            current_identity = str(current["identity_no"] or "").strip()
            current_license = str(current["license_no"] or "").strip()
            if current_identity or current_license:
                return current_identity == clean_identity and current_license == clean_license
            con.execute(
                "UPDATE users SET identity_no = ?, license_no = ? WHERE id = ?",
                (clean_identity, clean_license, user_id),
            )
            con.execute(
                "UPDATE documents SET status = 'Dogrulandi', detail = ? WHERE user_id = ? AND title = 'TC Kimlik Karti'",
                ("Dogrulandi", user_id),
            )
            con.execute(
                "UPDATE documents SET status = 'Dogrulandi', detail = ? WHERE user_id = ? AND title = 'Surucu Belgesi'",
                (f"Belge No: {clean_license}", user_id),
            )
            self._add_notification_with_connection(
                con,
                user_id,
                "Belgeler guncellendi",
                "TC kimlik ve ehliyet bilgileriniz guvenli sekilde kaydedildi.",
                "success",
            )
        return True

    def has_verified_documents(self, user_id: int) -> bool:
        user = self.get_user(user_id)
        if not user:
            return False
        identity_no = str(user.get("identity_no") or "").strip()
        license_no = str(user.get("license_no") or "").strip()
        return self.is_valid_identity_no(identity_no) and self.is_valid_license_no(license_no)

    @classmethod
    def is_valid_identity_no(cls, identity_no: str) -> bool:
        value = str(identity_no or "").strip()
        return len(value) == cls.IDENTITY_NO_LENGTH and value.isdigit()

    @classmethod
    def is_valid_license_no(cls, license_no: str) -> bool:
        value = str(license_no or "").strip()
        return len(value) == cls.LICENSE_NO_LENGTH and value.isdigit()

    def list_cars(
        self,
        search: str = "",
        category: str | None = None,
        categories: Iterable[str] | None = None,
        fuels: Iterable[str] | None = None,
        max_price: int | None = None,
        include_inactive: bool = False,
    ) -> list[dict[str, Any]]:
        where = []
        params: list[Any] = []
        if not include_inactive:
            where.append("active = 1")
        if search:
            where.append("(model LIKE ? OR brand LIKE ? OR category LIKE ?)")
            value = f"%{search}%"
            params.extend([value, value, value])
        category_values = [item for item in (categories or []) if item and item != "Tum Araclar"]
        if category and category != "Tum Araclar":
            category_values.append(category)
        category_values = list(dict.fromkeys(category_values))
        if category_values:
            where.append(f"category IN ({','.join('?' for _ in category_values)})")
            params.extend(category_values)
        if fuels is not None:
            fuel_list = [f for f in fuels if f]
            if fuel_list:
                where.append(f"fuel IN ({','.join('?' for _ in fuel_list)})")
                params.extend(fuel_list)
            else:
                where.append("1 = 0")
        if max_price:
            where.append("daily_price <= ?")
            params.append(max_price)
        sql = "SELECT * FROM cars"
        if where:
            sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY featured DESC, id ASC"
        with self.connect() as con:
            return self._rows(con.execute(sql, params).fetchall())

    def get_car(self, car_id: int) -> dict[str, Any] | None:
        with self.connect() as con:
            return self._row(con.execute("SELECT * FROM cars WHERE id = ?", (car_id,)).fetchone())

    def create_car(
        self,
        model: str,
        category: str,
        brand: str = "SIZCAR MOTORS",
        year: int = 2026,
        transmission: str = "Otomatik",
        fuel: str = "Benzin",
        seats: int = 4,
        daily_price: int = 12000,
        image_filename: str = "luxury_sports_car_1777911121566.png",
        status: str = "Musait",
        top_speed: str = "300 km/s",
        acceleration: str = "4.0s",
        engine: str = "Premium Motor",
        featured: int = 0,
    ) -> int:
        with self.connect() as con:
            cur = con.execute(
                """
                INSERT INTO cars
                (brand, model, category, year, transmission, fuel, seats, daily_price, rating,
                 image_filename, status, top_speed, acceleration, engine, featured, active, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 4.8, ?, ?, ?, ?, ?, ?, 1, ?)
                """,
                (
                    brand,
                    model,
                    category,
                    year,
                    transmission,
                    fuel,
                    seats,
                    daily_price,
                    image_filename,
                    status,
                    top_speed,
                    acceleration,
                    engine,
                    int(bool(featured)),
                    self._now(),
                ),
            )
            return int(cur.lastrowid)

    def update_car_status(self, car_id: int, status: str) -> None:
        with self.connect() as con:
            con.execute("UPDATE cars SET status = ? WHERE id = ?", (status, car_id))

    def update_car(self, car_id: int, **fields: Any) -> None:
        allowed = {
            "brand",
            "model",
            "category",
            "year",
            "transmission",
            "fuel",
            "seats",
            "daily_price",
            "image_filename",
            "status",
            "top_speed",
            "acceleration",
            "engine",
            "featured",
            "active",
        }
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return
        sql = "UPDATE cars SET " + ", ".join(f"{key} = ?" for key in updates) + " WHERE id = ?"
        with self.connect() as con:
            con.execute(sql, [*updates.values(), car_id])

    def delete_car(self, car_id: int) -> None:
        with self.connect() as con:
            con.execute("UPDATE cars SET active = 0 WHERE id = ?", (car_id,))

    @staticmethod
    def _reservation_datetime(date_value: str, time_value: str = "10:00") -> datetime:
        clean_date = str(date_value or "").strip()
        clean_time = str(time_value or "10:00").strip() or "10:00"
        return datetime.fromisoformat(f"{clean_date}T{clean_time}")

    @staticmethod
    def _intervals_overlap(start_a: datetime, end_a: datetime, start_b: datetime, end_b: datetime) -> bool:
        return start_a < end_b and end_a > start_b

    @classmethod
    def rental_days_for_interval(cls, pickup_date: str, pickup_time: str, dropoff_date: str, dropoff_time: str) -> int:
        start = cls._reservation_datetime(pickup_date, pickup_time)
        end = cls._reservation_datetime(dropoff_date, dropoff_time)
        if end <= start:
            raise ValueError("INVALID_DATE_RANGE")
        seconds = (end - start).total_seconds()
        return max(1, int((seconds + 86399) // 86400))

    def _busy_intervals(
        self,
        con: sqlite3.Connection,
        car_id: int,
        exclude_reservation_id: int | None = None,
    ) -> list[tuple[datetime, datetime]]:
        params: list[Any] = [car_id]
        sql = """
            SELECT id, pickup_date, pickup_time, dropoff_date, dropoff_time
            FROM reservations
            WHERE car_id = ? AND status IN ('Aktif', 'Onaylandi')
            """
        if exclude_reservation_id is not None:
            sql += " AND id != ?"
            params.append(exclude_reservation_id)
        sql += " ORDER BY pickup_date, pickup_time, dropoff_date, dropoff_time"
        rows = con.execute(sql, params).fetchall()
        intervals: list[tuple[datetime, datetime]] = []
        for row in rows:
            start = self._reservation_datetime(row["pickup_date"], row["pickup_time"])
            end = self._reservation_datetime(row["dropoff_date"], row["dropoff_time"])
            if end > start:
                intervals.append((start, end))
        return intervals

    def is_car_available(
        self,
        car_id: int,
        pickup_date: str,
        pickup_time: str,
        dropoff_date: str,
        dropoff_time: str,
    ) -> bool:
        start = self._reservation_datetime(pickup_date, pickup_time)
        end = self._reservation_datetime(dropoff_date, dropoff_time)
        if end <= start:
            return False
        with self.connect() as con:
            return not any(
                self._intervals_overlap(start, end, busy_start, busy_end)
                for busy_start, busy_end in self._busy_intervals(con, car_id)
            )

    def next_available_slot(self, car_id: int, requested_start: datetime, requested_duration: timedelta) -> datetime:
        duration = requested_duration if requested_duration.total_seconds() > 0 else timedelta(days=1)
        candidate = requested_start.replace(second=0, microsecond=0)
        with self.connect() as con:
            intervals = self._busy_intervals(con, car_id)
        changed = True
        while changed:
            changed = False
            candidate_end = candidate + duration
            for busy_start, busy_end in intervals:
                if self._intervals_overlap(candidate, candidate_end, busy_start, busy_end):
                    candidate = busy_end
                    changed = True
                    break
        return candidate

    def create_reservation(
        self,
        user_id: int,
        car_id: int,
        pickup_date: str,
        dropoff_date: str,
        location: str,
        extras_total: int,
        total_amount: int,
        discount_amount: int = 0,
        campaign_id: int | None = None,
        pickup_time: str = "10:00",
        dropoff_time: str = "10:00",
    ) -> int:
        if not self.has_verified_documents(user_id):
            raise ValueError("DOCUMENTS_NOT_VERIFIED")
        start = self._reservation_datetime(pickup_date, pickup_time)
        end = self._reservation_datetime(dropoff_date, dropoff_time)
        if end <= start:
            raise ValueError("INVALID_DATE_RANGE")
        days = self.rental_days_for_interval(pickup_date, pickup_time, dropoff_date, dropoff_time)
        with self.connect() as con:
            con.execute("BEGIN IMMEDIATE")
            if any(
                self._intervals_overlap(start, end, busy_start, busy_end)
                for busy_start, busy_end in self._busy_intervals(con, car_id)
            ):
                raise ValueError("CAR_NOT_AVAILABLE")
            cur = con.execute(
                """
                INSERT INTO reservations
                (user_id, car_id, pickup_date, pickup_time, dropoff_date, dropoff_time, location, days, extras_total,
                 discount_amount, campaign_id, total_amount, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Onaylandi', ?)
                """,
                (
                    user_id,
                    car_id,
                    pickup_date,
                    pickup_time,
                    dropoff_date,
                    dropoff_time,
                    location,
                    days,
                    extras_total,
                    max(0, int(discount_amount)),
                    campaign_id,
                    total_amount,
                    self._now(),
                ),
            )
            con.execute("UPDATE cars SET status = 'Kirada' WHERE id = ?", (car_id,))
            self._add_notification_with_connection(
                con,
                user_id,
                "Rezervasyon Onaylandi",
                "Arac kiralama isleminiz basariyla tamamlandi.",
                "success",
            )
            return int(cur.lastrowid)

    def list_reservations(self, user_id: int | None = None) -> list[dict[str, Any]]:
        sql = """
            SELECT r.*, c.model AS car_model, c.brand AS car_brand, c.image_filename, c.daily_price
            FROM reservations r
            JOIN cars c ON c.id = r.car_id
        """
        params: list[Any] = []
        if user_id is not None:
            sql += " WHERE r.user_id = ?"
            params.append(user_id)
        sql += " ORDER BY r.created_at DESC, r.id DESC"
        with self.connect() as con:
            return self._rows(con.execute(sql, params).fetchall())

    def extend_reservation(self, reservation_id: int, extra_days: int = 1) -> dict[str, Any] | None:
        extra_days = max(1, int(extra_days))
        with self.connect() as con:
            con.execute("BEGIN IMMEDIATE")
            row = con.execute(
                """
                SELECT r.*, c.daily_price, c.model AS car_model
                FROM reservations r
                JOIN cars c ON c.id = r.car_id
                WHERE r.id = ?
                """,
                (reservation_id,),
            ).fetchone()
            if row is None:
                return None

            pickup_time = row["pickup_time"] or "10:00"
            dropoff_time = row["dropoff_time"] or "10:00"
            dropoff = datetime.fromisoformat(row["dropoff_date"]).date() + timedelta(days=extra_days)
            start = self._reservation_datetime(row["pickup_date"], pickup_time)
            end = self._reservation_datetime(dropoff.isoformat(), dropoff_time)
            if any(
                self._intervals_overlap(start, end, busy_start, busy_end)
                for busy_start, busy_end in self._busy_intervals(con, int(row["car_id"]), int(row["id"]))
            ):
                raise ValueError("CAR_NOT_AVAILABLE")
            days = self.rental_days_for_interval(row["pickup_date"], pickup_time, dropoff.isoformat(), dropoff_time)
            total = (int(row["daily_price"]) * days) + int(row["extras_total"])
            con.execute(
                "UPDATE reservations SET dropoff_date = ?, days = ?, total_amount = ? WHERE id = ?",
                (dropoff.isoformat(), days, total, reservation_id),
            )
            self._add_notification_with_connection(
                con,
                int(row["user_id"]),
                "Kiralama suresi uzatildi",
                f"{row['car_model']} kiralama suresi {extra_days} gun uzatildi.",
                "success",
            )
            updated = con.execute(
                """
                SELECT r.*, c.model AS car_model, c.brand AS car_brand, c.image_filename, c.daily_price
                FROM reservations r
                JOIN cars c ON c.id = r.car_id
                WHERE r.id = ?
                """,
                (reservation_id,),
            ).fetchone()
            return dict(updated) if updated else None

    def cancel_reservation(self, reservation_id: int, user_id: int) -> bool:
        with self.connect() as con:
            row = con.execute(
                "SELECT r.car_id, r.status, c.model AS car_model "
                "FROM reservations r JOIN cars c ON c.id = r.car_id "
                "WHERE r.id = ? AND r.user_id = ?",
                (reservation_id, user_id)
            ).fetchone()
            
            if not row or row["status"] in ("Iptal", "Tamamlandi"):
                return False
                
            car_id = int(row["car_id"])
            con.execute("UPDATE reservations SET status = 'Iptal' WHERE id = ?", (reservation_id,))
            con.execute("UPDATE cars SET status = 'Musait' WHERE id = ?", (car_id,))
            
            self._add_notification_with_connection(
                con,
                user_id,
                "Rezervasyon İptal Edildi",
                f"{row['car_model']} kiralama işleminiz iptal edildi.",
                "info"
            )
            return True

    def create_campaign(
        self,
        title: str,
        description: str,
        target: str,
        notify: bool = False,
        discount_percent: int = 0,
        category: str = "Tum Araclar",
        starts_at: str | date | None = None,
        ends_at: str | date | None = None,
    ) -> int:
        code = self._campaign_code(title)
        discount_percent = max(0, min(90, int(discount_percent)))
        category = category.strip() or "Tum Araclar"
        start, end = self._campaign_date_range(starts_at, ends_at)
        with self.connect() as con:
            cur = con.execute(
                """
                INSERT INTO campaigns
                (title, description, target, category, discount_percent, code, active, starts_at, ends_at, created_at)
                VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?)
                """,
                (title.strip(), description.strip(), target.strip(), category, discount_percent, code, start, end, self._now()),
            )
            campaign_id = int(cur.lastrowid)
            if notify:
                self._notify_campaign_targets_with_connection(
                    con,
                    title.strip(),
                    description.strip(),
                    target.strip(),
                    category,
                    discount_percent,
                    code,
                    start,
                    end,
                )
            return campaign_id

    @staticmethod
    def _campaign_date_range(starts_at: str | date | None, ends_at: str | date | None) -> tuple[str, str]:
        today = date.today()
        start = today if starts_at is None else (starts_at if isinstance(starts_at, date) else date.fromisoformat(str(starts_at)))
        end = today + timedelta(days=7) if ends_at is None else (ends_at if isinstance(ends_at, date) else date.fromisoformat(str(ends_at)))
        if end < start:
            raise ValueError("INVALID_CAMPAIGN_DATES")
        return start.isoformat(), end.isoformat()

    @staticmethod
    def _campaign_is_current(campaign: dict[str, Any], on_date: date | None = None) -> bool:
        current = on_date or date.today()
        try:
            start = date.fromisoformat(str(campaign.get("starts_at") or current.isoformat()))
            end = date.fromisoformat(str(campaign.get("ends_at") or current.isoformat()))
        except ValueError:
            return True
        return start <= current <= end

    def _notify_campaign_targets_with_connection(
        self,
        con: sqlite3.Connection,
        title: str,
        description: str,
        target: str,
        category: str,
        discount_percent: int,
        code: str,
        starts_at: str,
        ends_at: str,
    ) -> None:
        target_sql = "role != 'admin' AND status = 'active'"
        if target == "Elite Uyeler":
            target_sql += " AND role = 'elite'"
        users = con.execute(f"SELECT id FROM users WHERE {target_sql}").fetchall()
        discount_text = f"%{discount_percent} indirim" if discount_percent else "özel ayrıcalık"
        category_text = "tum araclarda" if category == "Tum Araclar" else f"{category} kategorisinde"
        date_text = f"{starts_at} - {ends_at}"
        for user in users:
            self._add_notification_with_connection(
                con,
                int(user["id"]),
                f"Kampanya yayinda: {title}",
                f"{category_text} {discount_text}: {description} Tarih: {date_text}. Kodunuz: {code}",
                "info",
            )

    def get_admin_stats(self) -> dict[str, int]:
        with self.connect() as con:
            total_cars = int(con.execute("SELECT COUNT(*) FROM cars WHERE active = 1").fetchone()[0])
            active_reservations = int(
                con.execute("SELECT COUNT(*) FROM reservations WHERE status IN ('Aktif', 'Onaylandi')").fetchone()[0]
            )
            total_users = int(con.execute("SELECT COUNT(*) FROM users WHERE role != 'admin'").fetchone()[0])
            return {
                "total_cars": total_cars,
                "active_reservations": active_reservations,
                "total_users": total_users,
            }

    def list_recent_admin_operations(self, limit: int = 8) -> list[dict[str, Any]]:
        with self.connect() as con:
            rows = con.execute(
                """
                SELECT 'reservation' AS kind,
                       'Yeni Rezervasyon Onaylandi' AS title,
                       u.full_name || ', ' || c.model || ' aracini ' || r.days || ' gunlugune kiraladi.' AS message,
                       r.created_at AS created_at
                FROM reservations r
                JOIN users u ON u.id = r.user_id
                JOIN cars c ON c.id = r.car_id
                UNION ALL
                SELECT 'campaign' AS kind,
                       'Kampanya Yayinda' AS title,
                       title || ' hedef kitleye duyuruldu.' AS message,
                       created_at AS created_at
                FROM campaigns
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            return self._rows(rows)

    def list_campaigns(self, active_only: bool = True) -> list[dict[str, Any]]:
        sql = "SELECT * FROM campaigns"
        if active_only:
            sql += " WHERE active = 1"
        sql += " ORDER BY created_at DESC, id DESC"
        with self.connect() as con:
            return self._rows(con.execute(sql).fetchall())

    def list_campaigns_for_user(self, user_id: int) -> list[dict[str, Any]]:
        user = self.get_user(user_id)
        if not user or user["status"] != "active":
            return []
        with self.connect() as con:
            rows = con.execute(
                """
                SELECT * FROM campaigns
                WHERE active = 1
                  AND (
                    target = 'Tum Musteriler'
                    OR (? = 'elite' AND target = 'Elite Uyeler')
                    OR (? = 'admin')
                  )
                ORDER BY discount_percent DESC, created_at DESC, id DESC
                """,
                (user["role"], user["role"]),
            ).fetchall()
            return [campaign for campaign in self._rows(rows) if self._campaign_is_current(campaign)]

    def get_applicable_campaign(self, user_id: int, car_id: int) -> dict[str, Any] | None:
        car = self.get_car(car_id)
        if not car:
            return None
        car_category = str(car["category"])
        campaigns = [
            campaign
            for campaign in self.list_campaigns_for_user(user_id)
            if int(campaign.get("discount_percent") or 0) > 0
            and (campaign.get("category") in ("Tum Araclar", car_category))
        ]
        if not campaigns:
            return None
        return max(campaigns, key=lambda item: (int(item.get("discount_percent") or 0), int(item["id"])))

    def calculate_booking_total(self, user_id: int, car_id: int, days: int, extras_total: int = 0) -> dict[str, Any]:
        car = self.get_car(car_id)
        if not car:
            raise ValueError("CAR_NOT_FOUND")
        days = max(1, int(days))
        extras_total = max(0, int(extras_total))
        subtotal = int(car["daily_price"]) * days
        campaign = self.get_applicable_campaign(user_id, car_id)
        discount_percent = int(campaign["discount_percent"]) if campaign else 0
        discount_amount = int(subtotal * (discount_percent / 100))
        total = max(0, subtotal + extras_total - discount_amount)
        return {
            "subtotal": subtotal,
            "extras_total": extras_total,
            "discount_amount": discount_amount,
            "discount_percent": discount_percent,
            "campaign_id": int(campaign["id"]) if campaign else None,
            "campaign_title": campaign["title"] if campaign else "",
            "total": total,
        }

    def delete_campaign(self, campaign_id: int) -> None:
        with self.connect() as con:
            con.execute("UPDATE campaigns SET active = 0 WHERE id = ?", (campaign_id,))

    def claim_campaign(self, user_id: int, campaign_id: int) -> str | None:
        with self.connect() as con:
            campaign = con.execute(
                "SELECT * FROM campaigns WHERE id = ? AND active = 1",
                (campaign_id,),
            ).fetchone()
            if campaign is None:
                return None
            user_campaign_ids = {item["id"] for item in self.list_campaigns_for_user(user_id)}
            if int(campaign_id) not in user_campaign_ids:
                return None
            code = str(campaign["code"])
            self._add_notification_with_connection(
                con,
                user_id,
                "Kampanya kodu hazir",
                f"{campaign['title']} kampanya kodunuz: {code}",
                "success",
            )
            return code

    def list_notifications(self, user_id: int) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(
                con.execute("SELECT * FROM notifications WHERE user_id = ? ORDER BY is_read, id DESC", (user_id,)).fetchall()
            )

    def mark_notifications_read(self, user_id: int) -> None:
        with self.connect() as con:
            con.execute("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user_id,))

    def add_notification(self, user_id: int, title: str, message: str, type_: str = "info") -> int:
        with self.connect() as con:
            return self._add_notification_with_connection(con, user_id, title, message, type_)

    def _add_notification_with_connection(
        self, con: sqlite3.Connection, user_id: int, title: str, message: str, type_: str = "info"
    ) -> int:
        cur = con.execute(
            "INSERT INTO notifications (user_id, title, message, type, is_read, created_at) VALUES (?, ?, ?, ?, 0, ?)",
            (user_id, title, message, type_, self._now()),
        )
        return int(cur.lastrowid)

    def list_support_messages(self, user_id: int) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(
                con.execute("SELECT * FROM support_messages WHERE user_id = ? ORDER BY id", (user_id,)).fetchall()
            )

    def add_support_message(self, user_id: int, sender: str, message: str) -> int:
        with self.connect() as con:
            cur = con.execute(
                "INSERT INTO support_messages (user_id, sender, message, created_at) VALUES (?, ?, ?, ?)",
                (user_id, sender, message.strip(), self._now()),
            )
            return int(cur.lastrowid)

    def list_payment_methods(self, user_id: int) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(con.execute("SELECT * FROM payment_methods WHERE user_id = ?", (user_id,)).fetchall())

    def add_payment_method(
        self,
        user_id: int,
        card_type: str,
        masked_number: str,
        expiry: str,
        is_default: bool = False,
    ) -> int:
        with self.connect() as con:
            if is_default:
                con.execute("UPDATE payment_methods SET is_default = 0 WHERE user_id = ?", (user_id,))
            cur = con.execute(
                """
                INSERT INTO payment_methods (user_id, card_type, masked_number, expiry, is_default)
                VALUES (?, ?, ?, ?, ?)
                """,
                (user_id, card_type.strip(), masked_number.strip(), expiry.strip(), int(is_default)),
            )
            return int(cur.lastrowid)

    def delete_payment_method(self, method_id: int, user_id: int) -> None:
        with self.connect() as con:
            con.execute("DELETE FROM payment_methods WHERE id = ? AND user_id = ?", (method_id, user_id))

    def change_password(self, user_id: int, current_password: str, new_password: str) -> bool:
        if len(new_password) < 8:
            return False
        with self.connect() as con:
            row = con.execute("SELECT password_hash FROM users WHERE id = ?", (user_id,)).fetchone()
            if row is None or not self.verify_password(current_password, row["password_hash"]):
                return False
            con.execute("UPDATE users SET password_hash = ? WHERE id = ?", (self.hash_password(new_password), user_id))
            self._add_notification_with_connection(
                con,
                user_id,
                "Sifre guncellendi",
                "Hesap sifreniz basariyla guncellendi.",
                "success",
            )
            return True

    def list_documents(self, user_id: int) -> list[dict[str, Any]]:
        with self.connect() as con:
            return self._rows(con.execute("SELECT * FROM documents WHERE user_id = ?", (user_id,)).fetchall())

    def image_path(self, image_filename: str) -> Path:
        return self.assets_dir / image_filename

    @staticmethod
    def _row(row: sqlite3.Row | None) -> dict[str, Any] | None:
        if row is None:
            return None
        data = dict(row)
        for key in ("is_read", "active", "featured", "is_default"):
            if key in data:
                data[key] = bool(data[key])
        return data

    @classmethod
    def _rows(cls, rows: Iterable[sqlite3.Row]) -> list[dict[str, Any]]:
        return [cls._row(row) for row in rows if row is not None]

    @staticmethod
    def _now() -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def _date_diff_days(start: str, end: str) -> int:
        try:
            return (datetime.fromisoformat(end).date() - datetime.fromisoformat(start).date()).days
        except ValueError:
            return 1

    @staticmethod
    def _campaign_code(title: str) -> str:
        cleaned = "".join(ch for ch in title.upper() if ch.isalnum())
        return f"SZC-{cleaned[:4] or 'VIP'}"
