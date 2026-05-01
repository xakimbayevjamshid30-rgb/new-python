-- =========================================================================
-- JAMSHID RESTORANI - ENTERPRISE DARAJDAGI MA'LUMOTLAR BAZASI (POSTGRESQL)
-- =========================================================================

-- Ushbu arxitektura restoranning butun tizimini: buyurtmalar, omborxona,
-- yetkazib berish, sodiqlik dasturi (loyalty) va bron qilishni o'z ichiga oladi.

-- ==========================================
-- 1. FOYDALANUVCHILAR VA XAVFSIZLIK
-- ==========================================

CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL, -- admin, manager, chef, courier, customer
    description TEXT
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    phone VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'active', -- active, blocked, unverified
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_roles (
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    role_id INT REFERENCES roles(id) ON DELETE CASCADE,
    PRIMARY KEY (user_id, role_id)
);

CREATE TABLE user_profiles (
    user_id INT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50),
    avatar_url VARCHAR(255),
    loyalty_points INT DEFAULT 0, -- Mijozlar uchun bonus tizimi
    date_of_birth DATE
);

CREATE TABLE addresses (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(50), -- Uy, Ish
    address_line TEXT NOT NULL,
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    is_default BOOLEAN DEFAULT FALSE
);

-- ==========================================
-- 2. MENYU VA OMBORXONA (INVENTORY)
-- ==========================================

CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    parent_id INT REFERENCES categories(id) ON DELETE SET NULL, -- Kichik toifalar uchun
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    icon_name VARCHAR(50),
    sort_order INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE menu_items (
    id SERIAL PRIMARY KEY,
    category_id INT REFERENCES categories(id) ON DELETE RESTRICT,
    name VARCHAR(150) NOT NULL,
    slug VARCHAR(150) UNIQUE NOT NULL,
    description TEXT,
    base_price DECIMAL(10, 2) NOT NULL,
    image_url VARCHAR(255),
    preparation_time_mins INT, -- Tayyorlanish vaqti
    calories INT, -- Kaloriya miqdori
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Porsiyalar va hajmlar (Kichik, O'rta, Katta)
CREATE TABLE menu_item_variations (
    id SERIAL PRIMARY KEY,
    menu_item_id INT REFERENCES menu_items(id) ON DELETE CASCADE,
    variation_name VARCHAR(50) NOT NULL, -- masalan: '1 kg', '0.5 kg', 'Katta'
    price_adjustment DECIMAL(10, 2) NOT NULL DEFAULT 0 -- Asosiy narxga qo'shiladigan pul
);

-- Omborxona tizimi
CREATE TABLE ingredients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    unit VARCHAR(20) NOT NULL, -- kg, litr, dona
    stock_quantity DECIMAL(10, 2) DEFAULT 0,
    min_alert_quantity DECIMAL(10, 2) DEFAULT 0 -- Shu miqdorga tushganda ogohlantirish
);

-- Qaysi taomga qancha masalliq ketishi (Retsept)
CREATE TABLE recipes (
    menu_item_id INT REFERENCES menu_items(id) ON DELETE CASCADE,
    ingredient_id INT REFERENCES ingredients(id) ON DELETE CASCADE,
    quantity_needed DECIMAL(10, 2) NOT NULL,
    PRIMARY KEY (menu_item_id, ingredient_id)
);

-- ==========================================
-- 3. BUYURTMALAR VA TO'LOVLAR
-- ==========================================

CREATE TABLE promotions (
    id SERIAL PRIMARY KEY,
    code VARCHAR(20) UNIQUE NOT NULL,
    discount_percent DECIMAL(5, 2),
    discount_amount DECIMAL(10, 2),
    min_order_value DECIMAL(10, 2) DEFAULT 0,
    valid_from TIMESTAMP,
    valid_until TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    tracking_number VARCHAR(50) UNIQUE NOT NULL, -- BYR-100234
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    courier_id INT REFERENCES users(id) ON DELETE SET NULL, -- Yetkazib beruvchi
    type VARCHAR(20) NOT NULL, -- delivery, pickup, dine-in
    status VARCHAR(30) DEFAULT 'pending', -- pending, preparing, ready, on_the_way, delivered, cancelled
    
    subtotal DECIMAL(10, 2) NOT NULL,
    delivery_fee DECIMAL(10, 2) DEFAULT 0,
    promotion_id INT REFERENCES promotions(id) ON DELETE SET NULL,
    discount_total DECIMAL(10, 2) DEFAULT 0,
    tax DECIMAL(10, 2) DEFAULT 0,
    final_total DECIMAL(10, 2) NOT NULL,
    
    address_id INT REFERENCES addresses(id),
    special_notes TEXT,
    estimated_delivery_time TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(id) ON DELETE CASCADE,
    menu_item_id INT REFERENCES menu_items(id) ON DELETE RESTRICT,
    variation_id INT REFERENCES menu_item_variations(id) ON DELETE SET NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL,
    total_price DECIMAL(10, 2) NOT NULL,
    special_requests TEXT -- masalan: "Piyozi kamroq bo'lsin"
);

CREATE TABLE payments (
    id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(id) ON DELETE CASCADE,
    provider VARCHAR(50) NOT NULL, -- payme, click, uzcard, cash
    transaction_id VARCHAR(100),
    amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending', -- pending, success, failed, refunded
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- 4. BRON QILISH VA FIKRLAR
-- ==========================================

CREATE TABLE tables (
    id SERIAL PRIMARY KEY,
    table_number VARCHAR(10) UNIQUE NOT NULL,
    capacity INT NOT NULL,
    location VARCHAR(50), -- Zal, Teras, VIP xona
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE reservations (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    table_id INT REFERENCES tables(id) ON DELETE RESTRICT,
    guest_name VARCHAR(100) NOT NULL,
    guest_phone VARCHAR(20) NOT NULL,
    guests_count INT NOT NULL,
    reservation_time TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'pending', -- pending, confirmed, seated, completed, no_show
    special_requests TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    menu_item_id INT REFERENCES menu_items(id) ON DELETE CASCADE,
    order_id INT REFERENCES orders(id) ON DELETE SET NULL,
    rating INT NOT NULL CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    image_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- ASOSIY MA'LUMOTLARNI QO'SHISH (SEEDING)
-- ==========================================

INSERT INTO roles (name, description) VALUES
('admin', 'Tizimning to''liq huquqli boshqaruvchisi'),
('manager', 'Restoran menejeri, buyurtmalarni ko''radi'),
('chef', 'Oshpaz, faqat tayyorlanishi kerak bo''lgan taomlarni ko''radi'),
('courier', 'Kuryer, yetkazib berish ro''yxatini ko''radi'),
('customer', 'Oddiy mijoz');

-- Super Admin yaratish
INSERT INTO users (phone, email, password_hash) VALUES ('+998901234567', 'admin@jamshid.uz', 'hashed_password_here');
INSERT INTO user_roles (user_id, role_id) VALUES (1, 1);
INSERT INTO user_profiles (user_id, first_name, last_name) VALUES (1, 'Jamshid', 'Karimov');

-- Omborxona masalliqlari
INSERT INTO ingredients (name, unit, stock_quantity, min_alert_quantity) VALUES
('Qo''y go''shti', 'kg', 50.0, 10.0),
('Guruch (Lazer)', 'kg', 100.0, 20.0),
('Sabzi', 'kg', 80.0, 15.0),
('Piyoz', 'kg', 60.0, 10.0);
