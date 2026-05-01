/**
 * Jamshid Restorani - Modern IndexedDB Database
 * Hozirgi zamonga moslashtirilgan, kuchli va tezkor ma'lumotlar bazasi.
 */

class JamshidDB {
    constructor() {
        this.dbName = 'JamshidRestoDB_V4';
        this.version = 1;
        this.db = null;
    }

    async init() {
        return new Promise((resolve, reject) => {
            const request = indexedDB.open(this.dbName, this.version);

            request.onupgradeneeded = (event) => {
                const db = event.target.result;

                // Users
                if (!db.objectStoreNames.contains('users')) {
                    const usersOS = db.createObjectStore('users', { keyPath: 'id', autoIncrement: true });
                    usersOS.createIndex('phone', 'phone', { unique: true });
                }

                // Menu Items
                if (!db.objectStoreNames.contains('menu')) {
                    const menuOS = db.createObjectStore('menu', { keyPath: 'id', autoIncrement: true });
                    menuOS.createIndex('category', 'category', { unique: false });
                }

                // Orders
                if (!db.objectStoreNames.contains('orders')) {
                    const ordersOS = db.createObjectStore('orders', { keyPath: 'id' }); // id is like BYR-1001
                    ordersOS.createIndex('status', 'status', { unique: false });
                    ordersOS.createIndex('date', 'date', { unique: false });
                }
            };

            request.onsuccess = async (event) => {
                this.db = event.target.result;
                await this.seedData();
                resolve(true);
            };

            request.onerror = (event) => {
                console.error("Database error: ", event.target.errorCode);
                reject(event.target.error);
            };
        });
    }

    async seedData() {
        // Seed users
        const users = await this.getAll('users');
        if (users.length === 0) {
            await this.add('users', { phone: '+998901234567', role: 'admin', name: 'Jamshid Karimov' });
        }

        // Seed menu
        const menu = await this.getAll('menu');
        if (menu.length === 0) {
            const initialMenu = [
                // Milliy (Hot)
                { name: 'To\'y Oshi', price: 45000, category: 'milliy', img: 'besh.png', desc: 'An\'anaviy o\'zbek to\'y oshi, qo\'y go\'shti, mayiz, no\'xat va zira bilan. Eng mashhur taomimiz!' },
                { name: 'Choyxona Oshi', price: 40000, category: 'milliy', img: 'besh.png', desc: 'Asl choyxona oshi, sarimsoq piyoz va bedana tuxum bilan.' },
                { name: 'Qozon Kabob', price: 55000, category: 'milliy', img: 'gosht.webp', desc: 'Yumshoq qo\'y go\'shti va qovurilgan kartoshka, maxsus ziravorlar bilan.' },
                { name: 'Norin', price: 42000, category: 'milliy', img: 'image.png', desc: 'Mayda to\'g\'ralgan xamir va ot go\'shtidan tayyorlangan an\'anaviy taom.' },
                
                // Shashliklar
                { name: 'Qiyma Shashlik', price: 15000, category: 'shashlik', img: 'image.png', desc: 'Maxsus retsept asosida tayyorlangan yumshoq qiyma shashlik.' },
                { name: 'Jaz Shashlik (Qo\'y)', price: 22000, category: 'shashlik', img: 'qoy.jpg', desc: 'Yangi so\'yilgan qo\'y go\'shtidan tayyorlangan jaz shashlik.' },
                { name: 'Tovuq Shashlik', price: 14000, category: 'shashlik', img: 'tovuq.jpg', desc: 'Maxsus sousda marinadlangan tovuq lahm shashlik.' },
                { name: 'Jigar Shashlik', price: 13000, category: 'shashlik', img: 'image.png', desc: 'Dumba bilan pishirilgan yumshoq jigar.' },
                
                // Manti va Somsa
                { name: 'Manti', price: 30000, category: 'milliy', img: 'bir.png', desc: 'Qo\'y go\'shti va dumba qo\'shib tayyorlangan mazali manti (1 porsiya - 4 ta).' },
                { name: 'Qovurilgan Manti', price: 35000, category: 'milliy', img: 'bir.png', desc: 'Karsillab pishgan qovurma manti.' },
                { name: 'Tandir Somsa', price: 10000, category: 'milliy', img: 'image.png', desc: 'Asl jizzaxcha tandir somsa, go\'shti ko\'p.' },
                
                // Sho'rvalar
                { name: 'Mastava', price: 25000, category: 'shorva', img: 'uch.png', desc: 'O\'zbekona to\'yimli mastava, qaymoq bilan tortiladi.' },
                { name: 'Shovla', price: 28000, category: 'shorva', img: 'uch.png', desc: 'Go\'shtli va sabzavotli quyuq shovla.' },
                { name: 'Moxora', price: 30000, category: 'shorva', img: 'uch.png', desc: 'No\'xatli sho\'rva, katta go\'sht bo\'laklari bilan.' }
            ];
            for (let item of initialMenu) {
                await this.add('menu', item);
            }
        }
    }

    async add(storeName, data) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction([storeName], 'readwrite');
            const store = transaction.objectStore(storeName);
            const request = store.add(data);
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
    }

    async getAll(storeName) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction([storeName], 'readonly');
            const store = transaction.objectStore(storeName);
            const request = store.getAll();
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
    }

    async createOrder(orderData) {
        const orders = await this.getAll('orders');
        const newOrder = {
            id: 'BYR-' + (1000 + orders.length + 1),
            ...orderData,
            status: 'Kutilyapti',
            date: new Date().toISOString()
        };
        await this.add('orders', newOrder);
        return newOrder;
    }

    async getOrders() {
        const orders = await this.getAll('orders');
        return orders.sort((a, b) => new Date(b.date) - new Date(a.date));
    }

    async updateOrderStatus(orderId, newStatus) {
        return new Promise((resolve, reject) => {
            const transaction = this.db.transaction(['orders'], 'readwrite');
            const store = transaction.objectStore('orders');
            const request = store.get(orderId);
            
            request.onsuccess = () => {
                const order = request.result;
                if (order) {
                    order.status = newStatus;
                    const updateRequest = store.put(order);
                    updateRequest.onsuccess = () => resolve(true);
                } else {
                    resolve(false);
                }
            };
            request.onerror = () => reject(request.error);
        });
    }

    async getStatistics() {
        const orders = await this.getOrders();
        let totalRevenue = 0;
        let completedCount = 0;
        let pendingCount = 0;
        
        orders.forEach(o => {
            if (o.status !== 'Bekor qilindi') totalRevenue += o.total;
            if (o.status === 'Yetkazildi') completedCount++;
            if (o.status === 'Kutilyapti') pendingCount++;
        });

        return {
            totalOrders: orders.length,
            totalRevenue: totalRevenue,
            pendingCount: pendingCount,
            completedCount: completedCount
        };
    }
}

window.DB = new JamshidDB();
document.addEventListener('DOMContentLoaded', () => {
    window.DB.init().then(() => console.log('Yangi zamonaviy IndexedDB ishga tushdi!'));
});
