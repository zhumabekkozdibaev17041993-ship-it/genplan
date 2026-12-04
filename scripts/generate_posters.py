from pathlib import Path
import io, textwrap
import qrcode
import qrcode.image.svg
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, A3
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'; QR=OUT/'qr'; PDF=OUT/'pdf'; QR.mkdir(parents=True,exist_ok=True); PDF.mkdir(parents=True,exist_ok=True)
URL='https://shakhtinsk-public-hearings-2026.zhumabekkozdibaev170.chatgpt.site/'
FONT='C:/Windows/Fonts/arial.ttf'; BOLD='C:/Windows/Fonts/arialbd.ttf'
pdfmetrics.registerFont(TTFont('Arial',FONT));pdfmetrics.registerFont(TTFont('Arial-Bold',BOLD))
qr=qrcode.QRCode(version=None,error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=20,border=4);qr.add_data(URL);qr.make(fit=True)
img=qr.make_image(fill_color='#062a55',back_color='white').convert('RGB');img.save(QR/'qr-registration.png',quality=100)
factory=qrcode.image.svg.SvgPathImage;svg=qrcode.make(URL,image_factory=factory,box_size=20,border=4);svg.save(QR/'qr-registration.svg')
buf=io.BytesIO();img.save(buf,format='PNG');buf.seek(0)

def wrap(c,text,x,y,width,size,leading,font='Arial',color=(0.08,0.16,0.25),center=True):
    c.setFillColorRGB(*color);c.setFont(font,size);words=text.split();lines=[];line=''
    for w in words:
        test=(line+' '+w).strip()
        if pdfmetrics.stringWidth(test,font,size)<=width:line=test
        else:
            if line:lines.append(line)
            line=w
    if line:lines.append(line)
    for ln in lines:
        if center:c.drawCentredString(x,y,ln)
        else:c.drawString(x,y,ln)
        y-=leading
    return y

def poster(path,size):
    w,h=size;c=canvas.Canvas(str(path),pagesize=size);c.setFillColorRGB(0.965,0.98,0.995);c.rect(0,0,w,h,fill=1,stroke=0);c.setFillColorRGB(.025,.165,.333);c.rect(0,h*.75,w,h*.25,fill=1,stroke=0);c.setFillColorRGB(.79,.60,.18);c.rect(0,h*.742,w,h*.008,fill=1,stroke=0)
    y=h*.935;y=wrap(c,'ҚОҒАМДЫҚ ТЫҢДАУЛАР',w/2,y,w*.88,h*.033,h*.04,'Arial-Bold',(1,1,1));y=wrap(c,'ОБЩЕСТВЕННЫЕ СЛУШАНИЯ',w/2,y,w*.88,h*.028,h*.036,'Arial-Bold',(1,1,1));y-=h*.012;y=wrap(c,'Шахтинск қаласының бас жоспары. Түзету.',w/2,y,w*.88,h*.019,h*.026,'Arial',(1,1,1));y=wrap(c,'Генеральный план города Шахтинска. Корректировка.',w/2,y,w*.88,h*.019,h*.026,'Arial',(1,1,1));wrap(c,'07.12.2026  |  17:00',w/2,y-h*.006,w*.8,h*.024,h*.03,'Arial-Bold',(.94,.77,.32))
    q=w*.40;qx=(w-q)/2;qy=h*.37;c.setFillColorRGB(1,1,1);c.roundRect(qx-w*.025,qy-w*.025,q+w*.05,q+w*.05,w*.02,fill=1,stroke=0);c.drawImage(ImageReader(buf),qx,qy,q,q,mask='auto')
    y=qy-h*.045;y=wrap(c,'QR-КОДТЫ СКАНЕРЛЕҢІЗ',w/2,y,w*.9,h*.025,h*.031,'Arial-Bold',(.025,.165,.333));y=wrap(c,'ОТСКАНИРУЙТЕ QR-КОД',w/2,y,w*.9,h*.022,h*.029,'Arial-Bold',(.025,.165,.333));y-=h*.006;y=wrap(c,'Тіркеліңіз. Қатысыңыз. Дауыс беріңіз.',w/2,y,w*.9,h*.016,h*.022);y=wrap(c,'Зарегистрируйтесь. Участвуйте. Голосуйте.',w/2,y,w*.9,h*.016,h*.022)
    c.setFillColorRGB(.93,.95,.98);c.roundRect(w*.06,h*.06,w*.88,h*.145,w*.018,fill=1,stroke=0);y=h*.185;y=wrap(c,'«Сондықтан мен алдымызға өте маңызды стратегиялық мақсат қойдым. Қазақстан үш жыл ішінде міндетті түрде жаппай цифрлық ел болуы керек.»',w/2,y,w*.80,h*.0115,h*.016,'Arial-Bold');y=wrap(c,'«Поэтому мною поставлена стратегическая по своей важности задача превращения Казахстана в течение трех лет в полноценную цифровую страну.»',w/2,y-h*.003,w*.80,h*.0115,h*.016,'Arial-Bold');wrap(c,'Қ.-Ж. Тоқаевтың 2025 жылғы 8 қыркүйектегі Жолдауынан / Из Послания К.-Ж. Токаева от 8 сентября 2025 года',w/2,y-h*.006,w*.80,h*.0095,h*.013,'Arial',(.35,.43,.50))
    y=h*.043;y=wrap(c,'«Шахтинск қаласының жер қатынастары, сәулет және қала құрылысы бөлімі» ММ',w/2,y,w*.9,h*.0095,h*.013,'Arial-Bold',(.025,.165,.333));wrap(c,'ГУ «Отдел земельных отношений, архитектуры и градостроительства города Шахтинска»',w/2,y,w*.9,h*.0095,h*.013,'Arial-Bold',(.025,.165,.333));c.showPage();c.save()

poster(PDF/'poster-a4.pdf',A4);poster(PDF/'poster-a3.pdf',A3)

# 9:16 screen poster
W,H=1080,1920;im=Image.new('RGB',(W,H),'#f3f7fb');d=ImageDraw.Draw(im);f=lambda n,b=False:ImageFont.truetype(BOLD if b else FONT,n)
d.rectangle((0,0,W,520),fill='#062a55');d.rectangle((0,510,W,526),fill='#c99a2e')
def center_lines(text,y,font,fill,maxw=960,spacing=10):
    words=text.split();lines=[];line=''
    for word in words:
        test=(line+' '+word).strip()
        if d.textbbox((0,0),test,font=font)[2]<=maxw:line=test
        else:lines.append(line);line=word
    if line:lines.append(line)
    for line in lines:
        box=d.textbbox((0,0),line,font=font);d.text(((W-(box[2]-box[0]))/2,y),line,font=font,fill=fill);y+=box[3]-box[1]+spacing
    return y
y=90;y=center_lines('ҚОҒАМДЫҚ ТЫҢДАУЛАР',y,f(58,True),'white');y=center_lines('ОБЩЕСТВЕННЫЕ СЛУШАНИЯ',y,f(50,True),'white');y+=24;y=center_lines('Шахтинск қаласының бас жоспары. Түзету.',y,f(30),'white');y=center_lines('Генеральный план города Шахтинска. Корректировка.',y,f(30),'white');center_lines('07.12.2026  |  17:00',y+20,f(42,True),'#f1c75b')
q=img.resize((650,650));im.paste(q,((W-650)//2,610));y=1310;y=center_lines('QR-КОДТЫ СКАНЕРЛЕҢІЗ',y,f(40,True),'#062a55');y=center_lines('ОТСКАНИРУЙТЕ QR-КОД',y,f(36,True),'#062a55');y+=18;y=center_lines('Тіркеліңіз. Қатысыңыз. Дауыс беріңіз.',y,f(27),'#12263a');y=center_lines('Зарегистрируйтесь. Участвуйте. Голосуйте.',y,f(27),'#12263a');y+=20;y=center_lines('«Сондықтан мен алдымызға өте маңызды стратегиялық мақсат қойдым. Қазақстан үш жыл ішінде міндетті түрде жаппай цифрлық ел болуы керек.»',y,f(18,True),'#31465a',920);y=center_lines('«Поэтому мною поставлена стратегическая по своей важности задача превращения Казахстана в течение трех лет в полноценную цифровую страну.»',y,f(18,True),'#31465a',920);center_lines('Қ.-Ж. Тоқаевтың 2025 жылғы 8 қыркүйектегі Жолдауынан / Из Послания К.-Ж. Токаева от 8 сентября 2025 года',y+8,f(14),'#657789',950);center_lines('«Шахтинск қаласының жер қатынастары, сәулет және қала құрылысы бөлімі» ММ',1785,f(16,True),'#062a55',1000);center_lines('ГУ «Отдел земельных отношений, архитектуры и градостроительства города Шахтинска»',1825,f(16,True),'#062a55',1000)
im.save(OUT/'poster-9x16.png',quality=95)
print(URL)
