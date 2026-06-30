SAVOL: Virtual muhit nima uchun kerak? U qanday muammoni hal qiladi? 

JAVOBI: Avval qilgan loyihamizga kerak bolgan kutubxonalarning ma'lum darajadagi eski versiyalarni saqlashga yordam beradigan muhit.
Agar virtual environmentni ishlatmasak:

    avvalgi proektimzga o'zgartirish kiritishdan yana eski versiyalarni kompga install qilishimzga to'g'ri keladi vaholanki bitta kutubxonaning 2 ta versiyasini bitta muhitda saqlab bo'lmaydi bu degani keraksiz versionni uninstall qilamz degani va o'zgartirishni yakunlagan yana oxrgi versionga qaytib olishimiz kerak shu sababli 1 ta o'zgartirish uchun ancha vaqt version conversionga ketib qoladi shu sababli vitual environment juda foydali hisoblanadi





SAVOL: "makemigrations va migrate buyruqlari orasidagi farq nima? Qaysi biri birinchi ishlatiladi va nima uchun?"

JAVOB:makemigrations bu models.pydagi o'zgarishlarni aniqlaydi va migratsiya fayllarini yaratadi, migrate esa buni malumotlar bazasiga qo'llaydi





SAVOL: "Django'da ForeignKey da on_delete=models.CASCADE nima vazifani bajaradi? Agar Muallif o'chirilsa, uning Yozuvlari bilan nima bo'ladi?"

JAVOB: bu foreign key orqali o'chirilgan asosiy obyektga bog'langan boshqa obyektlarni ham o'chirishga yordam beradi agar muallif o'chirilsa uning youvlari ham avtomat o'chadi
