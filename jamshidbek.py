



# class Uchuvchi:
#     def __init__(self,samsalyot_madeli,samalyot_haydovchisi):
#         self.samsalyot_madeli = samsalyot_madeli
#         self.samalyot_haydovchisi = samalyot_haydovchisi 
#     def malimot(self):
#         return f"{self.samsalyot_madeli} {self.samalyot_haydovchisi }"
# class Harbiyuchuvchi(Uchuvchi):
#     def __init__(self, samsalyot_madeli, samalyot_haydovchisi):
#         super().__init__(samsalyot_madeli, samalyot_haydovchisi) 
#     def info(self):
#         return   f" samalyot haydavchisi : {self.samalyot_haydovchisi} va u haydaydigon samalyot madeli : {self.samsalyot_madeli}"
# uchuvchi1=Harbiyuchuvchi("B-2" ,"salim")
# print(uchuvchi1.info())


# class Kitob:
#     def __init__(self,kitob_nomi,kitob_yozgan_inson_nomi,kitob_yili):
#         self.kitob_nomi= kitob_nomi
#         self.kitob_yozgan_inson_nomi = kitob_yozgan_inson_nomi
#         self.kitob_yili= kitob_yili
#     def malimot(self):
#         return f"{self.kitob_nomi} ,{self.kitob_yozgan_insoni_nomi} ,{self.kitob_yili}"
# class Darslik(Kitob):
#     def __init__(self, kitob_nomi, kitob_yozgan_inson_nomi, kitob_yili,):
#         super().__init__(kitob_nomi, kitob_yozgan_inson_nomi, kitob_yili)
#     def info(self):
#         return f"kitob nomi bu  : {self.kitob_nomi} va uni ytozgan inson ni ismi : {self.kitob_yozgan_inson_nomi} va kitob yili {self.kitob_yili}"
# kitob1=Darslik("sariq devni minib", "nizom" , "1999")
# print(kitob1.info())



# class Hayvon:
#     def __init__(self, turi,yoshi,hayvon_ovozi):
#         self.turi = turi
#         self.yoshi = yoshi
#         self.hayvon_ovozi = hayvon_ovozi
#     def malimot(self):
#         return  f"hayvon turlati {self.turi} hayvon yoshi {self.yoshi} va hayvon ovozi : {self.hayvon_ovozi}"
# class It(Hayvon):
#     def __init__(self, turi, yoshi,hayvon_ovozi):
#         super().__init__(turi, yoshi,hayvon_ovozi)
#     def info(self):
#         return f"hayvon turi : {self.turi} hayvon yoshi {self.yoshi} va hayvon ovozi : {self.hayvon_ovozi}"
# hayvon1=It("it" , "2" , "vov vov")
# print(hayvon1.info())


# class Qurulma:
#     def __init__(self,qurilma_nomi,qurilma_madeli,qurilma_xotirasi):
#         self.qurilma_nomi = qurilma_nomi
#         self.qurilma_madeli = qurilma_madeli
#         self.qurilma_xotirasi = qurilma_xotirasi
#     def malimot(self):
#         return f"qurilma nomi {self.qurilma_nomi}\n qurilma madeli {self.qurilma_madeli}\n  qurilma xorirasi {self.qurilma_xotirasi} "
# class Noutbook(Qurulma):
#     def __init__(self, qurilma_nomi, qurilma_madeli, qurilma_xotirasi,qurilma_ekrani):
#         super().__init__(qurilma_nomi, qurilma_madeli, qurilma_xotirasi)       
#         self.qurilma_ekrani = qurilma_ekrani
#     def info_noutbook(self):
#         return f"qurilma nomi {self.qurilma_nomi}\n qurilma madeli"



# class Shaxs:
#     def __init__(self,ismi,fani):
#         self.ismi = ismi
#         self.fani  = fani
#     def malimot(self):
#         return f"shaxsni ismi {self.ismi}\n shaxsni fanlari {self.fani}"
# class Talaab(Shaxs):
#     def __init__(self, ismi, fani,qursi,yili):
#         super().__init__(ismi, fani)
#         self.qursi = qursi
#         self.yili = yili
#     def info(self):
#         return  f"shaxsni ismi {self.ismi}\n shaxsni fanlari {self.fani}\n shaxsni qursi {self.qursi}\n shaxsnoi yili {self.yili}"
# class Oqituvchi(Shaxs):
#     def __init__(self, ismi, fani,yili,oyliki):
#         super().__init__(ismi, fani)
#         self.yili  = yili
#         self.oyliki = oyliki
#     def info(self):
#         return f"{self.malimot}\n shaxsni yili {self.yili}\n shaxsni oyliki {self.oyliki}"
# tb=Talaab("salim","inglis tili",4,2011)
# print(tb.info())


# class Mahsulot:
#     def __init__(self,narxi,sroqi,turi):
#         self.narxi = narxi
#         self.sroqi = sroqi
#         self.turi = turi
#     def info(self):
#         return f"mevani narxi :{self.narxi}\n mevani sroqi esa: {self.sroqi}\n mevalar turi: {self.turi}"
# class Meva(Mahsulot):
#     def __init__(self, narxi, sroqi, turi,):
#         super().__init__(narxi, sroqi, turi,)
#     def info(self):
#         return f"{self.malimot()}\n"
# mh=Mahsulot(2100,2100," apple")
# print(mh.info())



# class Uy:
#     def __init__(self,uy_kvmatri,uy_manziuli):
#         self.uy_kvmatri = uy_kvmatri
#         self.uy_manziuli = uy_manziuli
#         self.joy_narxi =[5000000,7000000,10000000]
#     def narx_hisobla(self):
#         if self.uy_manziuli == "Toshkent":
#             return f"Toshkent dagi siz hohlagfan {self.uy_kvmatri} metri joy narxi P{self.uy_kvmatri * self.joy_narxi[2]}"
#         elif self.uy_manziuli == "urgaanch":
#             return f"urganch dagi siz hohlagfan {self.uy_kvmatri} metri joy narxi P{self.uy_kvmatri * self.joy_narxi[1]}"
#         elif self.uy_manziuli == "tumani":
#             return f"tumani dagi siz hohlagfan {self.uy_kvmatri} metri joy narxi P{self.uy_kvmatri * self.joy_narxi[0]}"
# jamshid = Uy("Tumani",100)
# print(jamshid.narx_hisobla())
        



# class Maktab:
#     def __init__(self,qilasi,yoshi,ismi,):
#         self.qilasi =qilasi
#         self.yoshi = yoshi
#         self.ismi = ismi
#     def malimot(self):
#         return f"oquvchining qilasi {self.qilasi}\n oquvchining yoshi {self.yoshi}\n oquvchining ismi {self.ismi} "
# class Sinif(Maktab):
#     def __init__(self, qilasi, yoshi, ismi,adresi):
#         super().__init__(qilasi, yoshi, ismi)
#         self.adresi = adresi
#     def info(self):
#         return f"{self.malimot()}\n oquvchining adresi {self.adresi}"
# o_q=Sinif(8,15,"salimboy","13 uy")
# print(o_q.info())




# class Texnika:
#     def __init__(self,narxi,madeli,mudati,tezliki):
#         self.narxi = narxi
#         self.madeli = madeli
#         self.mudati = mudati
#         self.tezliki = tezliki
#     def malimot(self):
#         return f"texnika narxi{self.narxi}\n texnika madeli{self.madeli}\n texnika mudati{self. mudati}\n texnika tezliki {self.tezliki}"
# class Printer(Texnika):
#     def __init__(self, narxi, madeli, mudati, tezliki,ekarani):
#         super().__init__(narxi, madeli, mudati, tezliki)
#         self.ekrani = ekarani
#         self.ekrani
#     def info(self):
#         return f"{self.malimot()}\n ekran sifati {self.ekrani}"
# p_r=Printer ("200$","2B","5 yilik" , "20K speed")
# print(p_r.info())




# class Inson:
#     def __init__(self,ismi,yoshi):
#         self.ismi = ismi
#         self.yoshi = yoshi
#     def malimot(self):
#         return f"doktir ni ismi {self.ismi}\n doktir ni yoshi: {self.yoshi}"
# class Doktir(Inson):
#     def __init__(self, ismi, yoshi,mutahasisi):
#         super().__init__(ismi, yoshi)
#         self.mutahasisi = mutahasisi
#     def info(self):
#         return f"{self.malimot()}\n doktir ni ishi : {self.mutahasisi}"
# d_r=Doktir("salim",15,"ayti ustasi")
# print(d_r.info())


# class Book:
#     def __init__(self,yili,yozuvchi_nomi,kitob_nomi):
#         self.yili  =yili
#         self.yozuvchi_nomi = yozuvchi_nomi
#         self.kitob_nomi = kitob_nomi
#     def malimot(self):
#         return f"kitob yili {self.yili}\n kitob egasi {self.yozuvchi_nomi}, kitob ni nomi : {self.kitob_nomi}"
# class Audiokitob(Book):
#     def __init__(self, yili, yozuvchi_nomi,kitob_nomi,kitob_beti):
#         super().__init__(yili,  yozuvchi_nomi , kitob_nomi)
#         self.kitob_beti = kitob_beti 
#     def info(self):
#         return f"{self.malimot()}\n kitobb ni beti  {self.kitob_beti}"
# book1=Audiokitob(1981,"salimboy","oq kema",210,)
# print(book1.info())
    

# class Qurilma :
#     def __init__(self,nomi,narxi , madeli,yili):
#         self.nomi = nomi
#         self.narxi = narxi
#         self.madeli = madeli
#         self.yili = yili
#     def malimot(self):
#         return f"qurul ma nomi {self.nomi}\n quril ma narxi {self.narxi}\n quril ma madeli {self.madeli}\n quril ma yili {self.yili}"
# class SmartWatch(Qurilma):
#     def __init__(self, nomi, narxi, madeli, yili,ekran_kataligi,ekran_tiniqligi):
#         super().__init__(nomi, narxi, madeli, yili)
#         self.ekran_kataligi = ekran_kataligi
#         self.ekran_tiniqligi = ekran_tiniqligi
#     def info(self):
#         return   f""  




# class Transfort:
# def __init__(self,tezlik,madeli,yili):
#         self.tezliki = tezlik
#         self.madeli = madeli
#         self.yili =yili
#     def Yiliki(self):
#         return f"Transfortlar  ishlab chiqarilgan yili {self.yili}"
#     def info (self):
#         return f"mashina tezliki {self.tezliki} mashina madeli{self.madeli}"
# class Avtomabil(Transfort):
#     def __init__(self, tezlik, madeli,yili):
#         super().__init__(tezlik, madeli,yili)
#     def Yiliki(self):
#         return f"mashinani ishlab chiqaril gan yili {self.yili}"
#     def info(self):
#         return f"mashina ni tezliki {self.tezliki} mahsinani masdeli {self.madeli} mashinani yili {self.yili} "
# class Velasabet(Transfort):
#     def __init__(self, tezlik, madeli, yili,turi):
#         super().__init__(tezlik, madeli, yili)
#         self.turi = turi
#     def Yiliki(self):
#         return f"velasabetni ishlab chiqarilgan yili : {self.yili}"
    
# Transfort [Yiliki("tez va kam sarflay digan mashina ni turi, turli oziga hos mashinalar"),
#            Velasabet("")
#           ]





# class Hayvon:
#     def __init__(self,hayvon_nomi,hayvon_ovozi,hayvon_turi):
#         self.hayvon_nomi  = hayvon_nomi
#         self.hayvon_ovozi = hayvon_ovozi
#         self.hayvon_turi = hayvon_turi
#     def hayvonlar(self):
#         f" hayvonlar ovozi va turlari "
#     def info(self):
#         return f"hayvon nnomi {self.hayvon_nomi} hayvon ovozi {self.hayvon_ovozi} hayvon turi {self.hayvon_turi}"
# class Mushik(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi,hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar (self):
#         return f'mushukni nomi {self.hayvon_nomi} va mushukni narxi 300$'
#     def info(self):
#         return f'hayvon nomi:{self.hayvon_nomi}\n hayvon ovozi {self.hayvon_ovozi}\n hayvon turi {self.hayvon_turi} '
# class Kuchuk(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi,hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar(self):
#         return f"kuchuk ni nomi : {self.hayvon_nomi} hayvon narxi : {self.hayvon_narxi}"
#     def info(self):
#         return f"hayvon nomi:{self.hayvon_nomi}\n hayvon ovozi {self.hayvon_ovozi}\n hayvon turi {self.hayvon_turi}"
#     hayvonlar[
#               Mushik("pipi ", "miyav miyav miyav", "ozingiz hohlagan turi","1000$"),
#               Kuchuk("reks ", "wow wow wow wow", "ozingiz hohlagan turi","1000$")
#              ]
# for Hayvon in hayvonlar:
#     print(Hayvon.info)
        

# class Hayvon:
#     def __init__(self,hayvon_turi,hayvon_km,hayvon_nomi ):
#         self.hayvon_turi = hayvon_turi
#         self.hayvon_km = hayvon_km
#         self.hayvon_nomi = hayvon_nomi
#     def speed(self):
#         return f"hayvon turi {self.hayvon_turi} hayvoni km {self.hayvon_km} hayvon tezliki {self.hayvon_speed}"
#     def info(self):
#         return f"hayvoni turi {self.hayvon_turi}\n hayvon ni  km {self.hayvon_km}\n hayvon nomi {self.hayvon_nomi} "
# class Qush(Hayvon):
#     def __init__(self, hayvon_turi, hayvon_km, hayvon_nomi,hayvon_speed):
#         super().__init__(hayvon_turi, hayvon_km, hayvon_nomi)
#         self.hayvon_speed = hayvon_speed
#     def hayvon_speed(self):
#         return f"hayvonmi turi {self.hayvon_turi} hayvoni km {self.hayvon_km}hayvoni speed di {self.hayvon_speed} "
#     def info(self):
#         return f"hayvoni turi {self.hayvon_turi}\n hayvon ni  km {self.hayvon_km}\n hayvon nomi {self.hayvon_nomi} "
# class Baliq(Hayvon):
#     def __init__(self, hayvon_turi, hayvon_km, hayvon_nomi,hayvon_speed):
#         super().__init__(hayvon_turi, hayvon_km, hayvon_nomi)
#         self.hayvon_speed = hayvon_speed
#     def hayvon_speed(self):
#         return f"hayvoni turi {self.hayvon_turi} hayvon ni  km {self.hayvon_km}\n hayvon nomi {self.hayvon_nomi}"
#     def info(self):
#         return f"hayvoni turi {self.hayvon_turi}\n hayvon ni  km {self.hayvon_km}\n hayvon nomi {self.hayvon_nomi}"
# hayvonlar=Hayvon()




# ]        
    
    

# class Oqutvchi:
#     def __init__(self,fani,oyliki,yonalishi):
#         self.fani = fani
#         self.oyliki = oyliki
#         self.yonalishi = yonalishi
#     def info(self):
#         return f"oquvchining fani {self.fani}\n oquvchining oyliki {self.oyliki}\n oqvchining yonalishi {self.yonalishi}"
# class 



 

# sozlar={
#     "key":"kalit",
#     "book":"kitob",
#     "mango":"mango",
#     "next":"keyin gi"
# }
# tarjima=input("soz kiritng:")
# print(sozlar.get(tarjima,"bunday soz mavjud emas"))

# sonlar={son for son in range(1,11) if son % 2==0}
# print(sonlar)


# def son_qosh(*a):
#     return sum(a)
# print(son_qosh(10,20,30,40,50))

# def kwarges(**toplam):
#     return toplam
# print(kwarges(ism="jamshid",yoshi="16"))

# yigindi=lambda a  ,  b,c :f"{a} katta" if a>b and a>c else("b kata" if b>a and b>c else("c katta" if c>a and c>b else("teng" if a==b==c else("iktasi teng")))) 
# print(yigindi(10,15,20))


# def sonlar(son):
#     if son==0:
#      return 0
#     return 1+ sonlar(son//10)
# print(sonlar(126))

# son="145"
# summa=0
# for i in son:
#     summa+=init(i)
# print(summa)

# class Mashina:
#     def __init__(self,mashina_puli,mashina_yili,mashina_soni):
#         self.mashina_puli= mashina_puli
#         self.mashina_yili = mashina_yili
#         self.mashina_soni  = mashina_soni
#     def info(self):
#         return f("self.mashina0")

# 1
# def chiqar(isim):
#     return f"salom {isim}"
# print(chiqar("jamshid") )
# 2
# def qaytar(son):            []
#     return son **2
# print(qaytar(2))
# 3
# def sonlar(*a):
#     return max(a)
# print(sonlar(10,20,30,40,50))
# ////////////////////////////////////////////////////////////////////////////
# import os                                                                     
# os.mkdir("jamshidbek")                                                        
# os.rmdir("jamshidbek")
# os.makedirs("jamshidbek")
# os.removedirs("jamshidbek")
# os.getcwd("jamshidbek")
# os.listdir("jamshidbek")
# print(os.system("jamshid"))
# os.path.exists("jamshid")
# ///////////////////////////////////////////////////////////////////////////////


# while True
#    weeks={
#     1:"dushanba",
#     2:"sesahnba",
#     3:"chorshanba",
#     4:"paysanba",
#     5:"juma",
#     6:"shanba",
#     7:"yaksanba"
# }
#    kun_raqami= input("kun raqami kiritng :")
#    hafta_kun = weeks[kun_raqami]
#    print(hafta_kun)
#    play_agein = input("yes/no")
#    if play_agein == "no":
#     break
 



# class Hayvon:
#     def __init__(self,hayvon_nomi,hayvon_ovozi,hayvon_turi):
#         self.hayvon_nomi  = hayvon_nomi
#         self.hayvon_ovozi = hayvon_ovozi
#         self.hayvon_turi = hayvon_turi
#     def hayvonlar(self):
#         f" hayvonlar ovozi va turlari "
#     def info(self):
#         return f"hayvon nnomi {self.hayvon_nomi} hayvon ovozi {self.hayvon_ovozi} hayvon turi {self.hayvon_turi}"
# class Mushik(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi,hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar (self):
#         return f'mushukni nomi {self.hayvon_nomi} va mushukni narxi 300$'
#     def info(self):
#         return f'hayvon nomi:{self.hayvon_nomi}\n hayvon ovozi {self.hayvon_ovozi}\n hayvon turi {self.hayvon_turi} '
# class Kuchuk(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi,hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar(self):
#         return f"kuchuk ni nomi : {self.hayvon_nomi} hayvon narxi : {self.hayvon_narxi}"
#     def info(self):
#         return f"hayvon nomi:{self.hayvon_nomi}\n hayvon ovozi {self.hayvon_ovozi}\n hayvon turi {self.hayvon_turi}"








# class Hayvon:
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi):
#         self.hayvon_nomi = hayvon_nomi
#         self.hayvon_ovozi = hayvon_ovozi
#         self.hayvon_turi = hayvon_turi
#     def hayvonlar(self):
#         return "Hayvonlar ovozi va turlari"
#     def info(self):
#         return f"Hayvon nomi: {self.hayvon_nomi}\nHayvon ovozi: {self.hayvon_ovozi}\nHayvon turi: {self.hayvon_turi}"
# class Mushik(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi, hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar(self):
#         return f"Mushuk nomi: {self.hayvon_nomi}, narxi: {self.hayvon_narxi}"
#     def info(self):
#         return (
#             f"Mushuk nomi: {self.hayvon_nomi}\n"
#             f"Ovozi: {self.hayvon_ovozi}\n"
#             f"Turi: {self.hayvon_turi}\n"
#             f"Narxi: {self.hayvon_narxi}"
#         )
# class Kuchuk(Hayvon):
#     def __init__(self, hayvon_nomi, hayvon_ovozi, hayvon_turi, hayvon_narxi):
#         super().__init__(hayvon_nomi, hayvon_ovozi, hayvon_turi)
#         self.hayvon_narxi = hayvon_narxi
#     def hayvonlar(self):
#         return f"Kuchuk nomi: {self.hayvon_nomi}, narxi: {self.hayvon_narxi}"
#     def info(self):
#         return (
#             f"Kuchuk nomi: {self.hayvon_nomi}\n"
#             f"Ovozi: {self.hayvon_ovozi}\n"
#             f"Turi: {self.hayvon_turi}\n"
#             f"Narxi: {self.hayvon_narxi}"
#         )
# hayvonlar = [
#     Mushik("CHICHI", "miyav miyav", "uy mushugi", "300$"),
#     Kuchuk("Reks", "wow wow", "uy kuchugi", "200$")
# ]
# for hayvon in hayvonlar:
#     print(hayvon.info())


# class User:
#     def __init__(self, name):
#         self.name = name
# u = User("Ali")
    
 
# class User:
#     def __str__(self):
#         return "Bu User obyekt"

# print(User())


# class A:
#     def __eq__(self, other):
#         return True
#     print(A() == 5) # type: ignore

 
# class Doktor:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.bemorlar = []
#     def add_bemor(self, bemor_nomi):
#         self.bemorlar.append(bemor_nomi)
#     def count_bemor(self):
#         return len(self.bemorlar)
#     def show_bemorlar(self):
#         for index, nomi in enumerate(self.bemorlar, start=1):
#             print(f"{index}. {nomi}")
# class Shifoxona:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.doktorlar = []
#     def add_doktor(self, doktor):
#         self.doktorlar.append(doktor)
#     def show_doktorlar(self):
#         for index, doktor in enumerate(self.doktorlar, start=1):
#             print(f"{index}. {doktor.nomi}")
# class Bemor:
#     def __init__(self, nomi):
#         self.nomi = nomi
#     def choose_doktor(self, doktor):
#         doktor.add_bemor(self.nomi)
#         print(f"{self.nomi} {doktor.nomi} ga navbatga yozildingiz")
#         print(f"Navbatda: {doktor.count_bemor()} ta bemor bor")
# bemor1 = Bemor("Abduvaid")
# doktor1 = Doktor("Dr. Jamshid")
# shifoxona1 = Shifoxona("1-son shifoxona")
# shifoxona1.add_doktor(doktor1)
# bemor1.choose_doktor(doktor1)

    

# class Avto:
#     def __init__(self, nomi):
#         self.nomi = nomi
# class Avtosalon:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.avtolar = []
#         self.mijozlar = []
#     def add_avto(self, avto):
#         self.avtolar.append(avto)
#     def show_avto(self):
#         for index, avto in enumerate(self.avtolar):
#             print(f"{index+1}. {avto.nomi}")
#     def add_mijoz(self, mijoz):
#         self.mijozlar.append(mijoz)
#     def count_mijoz(self):
#         return len(self.mijozlar)
# class Mijoz:
#     def __init__(self, nomi):
#         self.nomi = nomi
#     def choose_avto(self, salon):
#         salon.add_mijoz(self)
#         print(f"{self.nomi} {salon.nomi} saloniga navbatga yozildi")
#         print(f"Navbatda: {salon.count_mijoz()} ta mijoz")
# avto1 = Avto("malibu")
# avto2 = Avto("cobalt")
# avtosalon1 = Avtosalon("salon")
# avtosalon1.add_avto(avto1)
# avtosalon1.add_avto(avto2)
# mijoz1 = Mijoz("Jamshid")
# avtosalon1.show_avto()
# mijoz1.choose_avto(avtosalon1)
    



# class Ovqat:
#     def __init__(self,nomi):
#         self.nomi = nomi
#         self.narxi = []
#     def info(self):
#         return f"ovqatning narxi: {self.narxi}"
# class Restaran:
#     def __init__(self,nomi):
#         self.nomi = nomi
#         self.ovqatlar = []
#     def add_ovqat(self,ovqat):
#         self.ovqatlar.append(ovqat)
#     def show_ovqat(self):
#         for index , ovqat in enumerate(self.ovqatlar):
#             print(f"{index+1}  {ovqat.nomi}")
#     def add_mijoz(self,mijoz):
#         self.mijozlar .append(mijoz ) 
#     def count_mijoz(self):
#         return len(self.mijozlar)
# class Mijozlar:
#     def __init__(self,nomi):
#         self.nomi = nomi
#     def choose_ovqat(self, mijozlar):
#         mijozlar.add_mijoz(self)
#         print(f"{self.nomi} {mijozlar.nomi} toam uchun buyurt ma berdingiz")
#         print(f"Navbatda: {ovqat.count_mijoz()} ta mijoz")
# ovqat1 = Ovqat("palov")
# ovqat2 = Ovqat("shashlik")
# restaran1 =Restaran(" polvon")
# restaran1.add_ovqat(ovqat1)
# restaran1.add_ovqat(ovqat2)
# mijoz1 = Mijozlar("Jamshid")
# restaran1.show_ovqat()
# mijoz1.choose_ovqat(restaran1)       



# class Dokon:
#     def __init__(self, dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.mahsulotlar = []
#     def add_info(self, mahsulot_nomi, mahsulot_narxi):
#         royhat = f"{mahsulot_nomi} - {mahsulot_narxi} so'm"
#         self.mahsulotlar.append(royhat)
#     def info(self):
#         return "\n".join(self.mahsulotlar)
# dokon1 = Dokon("jamshid dokon")
# dokon2 = Dokon("nizomjon dokon")
# dokon2.add_info("tuhum",2000)
# dokon1.add_info("Non", 2000)
# dokon1.add_info("Sut", 6000)
# dokon1.add_info("Shakar", 10000) 
# print("Do'kon nomi:", dokon1.dokon_nomi)
# print("do'kon nomi",dokon2.dokon_nomi)
# print("Mahsulotlar:")
# print(dokon1.info())
# print(dokon2.info())


# class Maktab:
#     def __init__(self, oquvchi_nomi, oquvchi_yoshi, oquvchi_sinifi):
#         self.oquvchi_nomi = oquvchi_nomi
#         self.oquvchi_yoshi = oquvchi_yoshi
#         self.oquvchi_sinifi = oquvchi_sinifi
#     def info_oquvchi(self):
#         return f"O'quvchi: {self.oquvchi_nomi}\nYoshi: {self.oquvchi_yoshi}\nSinfi: {self.oquvchi_sinifi}"
# class Oquvchi:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.royhat = []
#     def create_oquvchi(self, oquvchi_nomi, oquvchi_yoshi, oquvchi_sinifi):
#         oquvchi = Maktab(oquvchi_nomi, oquvchi_yoshi, oquvchi_sinifi)
#         self.royhat.append(oquvchi)
#         print("O'quvchi muvaffaqiyatli qo'shildi 😀")
#     def update_oquvchi(self, oquvchi_nomi, oquvchi_yoshi = None, oquvchi_sinifi = None):
#         for i in self.royhat:
#             if i.oquvchi_nomi == oquvchi_nomi:
#                 if oquvchi_yoshi is   None:
#                     i.oquvchi_yoshi = oquvchi_yoshi
#                 if oquvchi_sinifi is  None:
#                     i.oquvchi_sinifi = oquvchi_sinifi
#                 print("Ma'lumot yangilandi ")
#                 return
#         print("Bunday o'quvchi topilmadi ")
#     def show_oquvchilar(self):
#         for i in self.royhat:
#             print(i.info_oquvchi())
# maktab = Oquvchi("jamshid")      
# maktab.create_oquvchi("salimbek", 15, "8-A")
# maktab.show_oquvchilar()
# maktab.update_oquvchi("nizom", oquvchi_yoshi=15)
# maktab.show_oquvchilar()



# class User:
#     def __init__(self,nomi,pasword,idd,email):
#         self.nomi = nomi
#         self.pasword = pasword
#         self.id = idd
#         self.email =email
#     def info(self):
#         return f"user nomi :{self.nomi}\n user paswordi :  {self.pasword}\n user id si {self.idd}\n user ni emaili {self.email}"
# class Mlimot:
#     def __init__(self,tanlamoq):
#         self.tanlamaoq = tanlamoq
#         self.royhat= []
#     def create_malimot(self,nomi,pasword,idd,email):
#         user = Malimot(self,nomi,pasword,idd,email)
#         self.royhat.append(user)
#         print("malimot muvaffaqiyatli qo'shildi😀")
#     def update_malimot(self, nomi, pasword = None, idd= None,email = None):
#         for i in self.royhat:
#             a=input("id=")  
#             if i.nomi == nomi:
#                 if pasword  is   None:
#                     i.pasword = pasword
#                 if idd is  None:
#                     i.idd = id
#                 if email is None:
#                     i.eamil = email
#                 print("Ma'lumot yangilandi ")
#                 return
#         print("Bunday malimot  mavjud emas ")
#     def show_malimot(self):
#      for i in self.royhat:
#     print(i.info_oquvchi())
# user



# class Book:
#     def __init__(self, book_name):
#         self.book_name = book_name
#         self.royhat = []
#     def book_qosh(self, yangi_kitob):
#         self.royhat.append(yangi_kitob)
#         print(f"{yangi_kitob} ro'yxatga qo'shildi.")
#     def royhatni_kor(self):
#         if not self.royhat:
#             print("Ro'yxat bo'sh.")
#         else:
#             print("Kitoblar ro'yxati:")
#             for i, kitob in enumerate(self.royhat, 1):
#                 print(f"{i}. {kitob}")
# b1 = Book("Kutubxona")
# b1.book_qosh("Alkimyogar")
# b1.book_qosh("O'tkan kunlar")
# b1.royhatni_kor()



# class Book:
#     def __init__(self,name):
#         self.name = name
#         self.royhat= [ ]
#     def add_book(self,yangi_kitob):
#         self.royhat.append(yangi_kitob)
#         print(f"{yangi_kitob} ro'yxatga qo'shildi.")
#     def info(self):
#         return f"kitob nomi {self.name} va uni yoz gan otgan kunlar"
# kutubhona=Book("otgan kunlar")
# print(kutubhona.info())


    
# class Kalkulyator:
#     def __init__(self, son1, son2):
#         self.son1 = son1
#         self.son2 = son2
#     def qoshish(self):
#         return self.son1 + self.son2
#     def ayirish(self):
#         return self.son1 - self.son2
#     def kopaytirish(self):
#         return self.son1 * self.son2
#     def bolish(self):
#         if self.son2 != 0:
#             return self.son1 / self.son2
#         else:
#             return "0 ga bo'lish mumkin emas!"
# son1 = float(input("Birinchi sonni kiriting: "))
# son2 = float(input("Ikkinchi sonni kiriting: "))
# kalk = Kalkulyator(son1, son2)
# print("\n1 - Qo'shish")
# print("2 - Ayirish")
# print("3 - Ko'paytirish")
# print("4 - Bo'lish")
# tanlov = input("Amalni tanlang: ")
# if tanlov == "1":
#     print("Natija:", kalk.qoshish())
# elif tanlov == "2":
#     print("Natija:", kalk.ayirish())
# elif tanlov == "3":
#     print("Natija:", kalk.kopaytirish())
# elif tanlov == "4":
#     print("Natija:", kalk.bolish())
# else:
#     print("Noto'g'ri tanlov!")




# class Dokon:
#     def __init__(self, dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.mahsulotlar = []
#     def add_info(self, mahsulot_nomi, mahsulot_narxi):
#         royhat = f"{mahsulot_nomi} - {mahsulot_narxi} so'm"
#         self.mahsulotlar.append(royhat)
#     def info(self):
#         return "\n".join(self.mahsulotlar)    
# dokon1 =Dokon("jamshid shop"):
# dokon2 =() 
              

# import csv
# with open("data.csv","w", newline=" ")as f:
#     writer=csv.writer(f)
#     writer.writerow(["ism","yosh"])
#     writer.writerow(["jamshid",15])










   









     
 










        
        
        