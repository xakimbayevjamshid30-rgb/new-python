import time, random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "token"
ADMIN_ID = 20111007   
TIME_LIMIT = 20
TESTS = {
    "Easy": [
        {"question":"Python dasturida ekranga chiqarish uchun qaysi funksiya ishlatiladi?",
         "options":["echo()","print()","write()"], "answer":1},
        {"question":"Komment (izoh) qaysi belgi bilan yoziladi?",
         "options":["//","#","/* */"], "answer":1},
        {"question":"int qanday ma’lumot turi?",
         "options":["Matn","B utun son","Haqiqiy son"], "answer":1},
        {"question":"bool ma’lumot turi qaysi qiymatlarni oladi?",
         "options":["1 va 0","True va False","yes va no"], "answer":1},
        {"question":"List qaysi qavs bilan yoziladi?",
         "options":["()","{}","[]"], "answer":2},
        {"question":"Tuple qanday xususiyatga ega?",
         "options":["O‘zgaruvchan","O‘zgarmas","Tartibsiz"], "answer":1},
        {"question":"Set ning asosiy xususiyati qaysi?",
         "options":["Takror element bo‘ladi","Tartibli bo‘ladi","Takrorlanmas elementlar"], "answer":2},
        {"question":"Dictionary nimadan iborat?",
         "options":["Faqat qiymatlar","Faqat kalitlar","Kalit va qiymat"], "answer":2}
    ],

    "Medium": [
        {"question":"5 // 2 natijasi nechaga teng?",
         "options":["2.5","2","3"], "answer":1},
        {"question":"== operatori nima qiladi?",
         "options":["Qiymat beradi","Taqqoslaydi","Qo‘shadi"], "answer":1},
        {"question":"if / elif / else nimaga xizmat qiladi?",
         "options":["Takrorlashga","Shart tekshirishga","Funksiya yaratishga"], "answer":1},
        {"question":"for loop qachon ishlatiladi?",
         "options":["Shart tekshirishda","Ketma-ketlikni aylanishda","Xatoni ushlashda"], "answer":1},
        {"question":"break operatori nima qiladi?",
         "options":["Siklni to‘xtatadi","Keyingi aylanishga o‘tadi","Hech narsa qilmaydi"], "answer":0},
        {"question":"continue operatori nima qiladi?",
         "options":["Siklni to‘xtatadi","Keyingi iteratsiyaga o‘tadi","Funksiyadan chiqadi"], "answer":1},
        {"question":"List comprehension qaysi ko‘rinishda yoziladi?",
         "options":["[x for x in list]","(x for x in list)","{x for x in list}"], "answer":0}
    ],

    "Hard": [
        {"question":"*args nimani bildiradi?",
         "options":["Kalitli argumentlar","Cheksiz pozitsion argumentlar","Bitta argument"], "answer":1},
        {"question":"**kwargs nimani bildiradi?",
         "options":["List","Tuple","Kalit-qiymat argumentlar"], "answer":2},
        {"question":"Lambda funksiyaning xususiyati qaysi?",
         "options":["Ko‘p qatorli","Nomsiz va qisqa","Faqat def bilan"], "answer":1},
        {"question":"Rekursiya nima?",
         "options":["Boshqa funksiya chaqirish","Funksiya o‘zini chaqirishi","Sikl ichida ishlash"], "answer":1},
        {"question":"pass operatori nima qiladi?",
         "options":["Xatolik beradi","Hech narsa bajarmaydi","Siklni to‘xtatadi"], "answer":1},
        {"question":"dict comprehension qaysi qavs bilan yoziladi?",
         "options":["[]","()","{}"], "answer":2}
    ]
}


users = {}
history = {}
ratings = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[lvl] for lvl in TESTS.keys()]
    kb.append(["🏆 Reyting", "📜 Tarix"])
    if update.message.from_user.id == ADMIN_ID:
        kb.append(["➕ Savol qo‘shish"])
    await update.message.reply_text(
        "🐍 Python Test Bot\nDarajani tanlang:",
        reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True))

 
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.message.from_user.id
    name = update.message.from_user.first_name
    text = update.message.text

  
    if text=="🏆 Reyting":
        r = sorted(ratings,key=lambda x:x["score"],reverse=True)[:10]
        msg="🏆 TOP NATIJALAR:\n"
        for i,x in enumerate(r,1):
            msg+=f"{i}. {x['name']} — {x['score']} ({x['percent']}%)\n"
        await update.message.reply_text(msg or "Bo‘sh")
        return

   
    if text=="📜 Tarix":
        h = history.get(uid,[])
        if not h:
            await update.message.reply_text("Tarix yo‘q")
            return
        msg="📜 SENING TARIXING:\n"
        for x in h[-5:]:
            msg+=f"{x['level']} | {x['score']} | {x['percent']}% | {x['time']}s\n"
        await update.message.reply_text(msg)
        return

  
    if text in TESTS:
        qs = TESTS[text].copy()
        random.shuffle(qs)
        users[uid]={"level":text,"qs":qs,"i":0,"score":0,"start":time.time(),"qtime":time.time(),"name":name}
        await send_q(update,uid)
        return

    if uid not in users:
        await update.message.reply_text("/start bosing")
        return

    d = users[uid]
    q = d["qs"][d["i"]]
    if time.time()-d["qtime"]<=TIME_LIMIT:
        if text==q["options"][q["answer"]]:
            d["score"]+=1
    d["i"]+=1
    if d["i"]<len(d["qs"]):
        await send_q(update,uid)
    else:
        total=len(d["qs"])
        percent=round(d["score"]/total*100,2)
        total_time=round(time.time()-d["start"],1)
       
        history.setdefault(uid,[]).append({"level":d["level"],"score":d["score"],"percent":percent,"time":total_time})
      
        ratings.append({"name":d["name"],"score":d["score"],"percent":percent})
        await update.message.reply_text(f"✅ Tugadi!\n🎯 {d['score']}/{total}\n📊 {percent}%\n⏱ {total_time}s")
        del users[uid]

async def send_q(update, uid):
    d = users[uid]
    q = d["qs"][d["i"]]
    d["qtime"]=time.time()
    kb = [[o] for o in q["options"]]
    await update.message.reply_text(f"❓ {q['question']}\n⏱ {TIME_LIMIT}s",
                                    reply_markup=ReplyKeyboardMarkup(kb, resize_keyboard=True))


app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
app.run_polling()