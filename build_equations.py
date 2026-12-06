import os,random
from fractions import Fraction
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
random.seed(1111)
os.makedirs('output/pdf',exist_ok=True);os.makedirs('tmp/pdfs',exist_ok=True)
pdfmetrics.registerFont(TTFont('KR',r'C:\Windows\Fonts\malgun.ttf'))
def lin(a,b):
 s=('x' if a==1 else '-x' if a==-1 else f'{a}x')
 return s+(f' + {b}' if b>0 else f' - {-b}' if b<0 else '')
problems=[];answers=[];seen=set()
for i in range(100):
 while True:
  a=random.randint(2,12);b=random.randint(-15,15);c=random.randint(1,9);d=random.randint(-20,20)
  typ=i//20
  if typ==0:
   x=random.randint(-12,12);eq=f'{lin(a,b)} = {a*x+b}';sol=Fraction(x)
  elif typ==1:
   if a==c:continue
   x=random.randint(-10,10);eq=f'{lin(a,b)} = {lin(c,(a-c)*x+b)}';sol=Fraction(x)
  elif typ==2:
   x=random.randint(-10,10);eq=f'{a}({lin(1,b)}) = {a*(x+b)}';sol=Fraction(x)
  elif typ==3:
   x=random.randint(-10,10);eq=f'{a}({lin(1,b)}) {"+" if d>=0 else "-"} {abs(d)} = {lin(c,(a-c)*x+a*b+d)}'
   if a==c:continue
   sol=Fraction(x)
  else:
   eq=f'{lin(a,b)} = {lin(c,d)}'
   if a==c:continue
   sol=Fraction(d-b,a-c)
   if sol.denominator==1:continue
  if eq not in seen:seen.add(eq);problems.append(eq);answers.append(str(sol));break
assert len(problems)==len(set(problems))==100
out='output/pdf/Sunnys_Math_일차방정식_100문제.pdf'
w,h=A4;cv=canvas.Canvas(out,pagesize=A4)
for p in range(17):
 cv.setTitle("Sunny's Math - Linear Equations")
 cv.setFillColorRGB(.09,.19,.29);cv.setFont('Helvetica',23);cv.drawString(17*mm,h-20*mm,"Sunny's Math")
 cv.setFont('KR',10);cv.drawString(17*mm,h-29*mm,'일차방정식 | 다음 방정식을 풀어 x의 값을 구하세요.')
 cv.setFont('KR',8);cv.drawRightString(w-17*mm,h-20*mm,f'{p+1} / 17')
 cw=(w-34*mm-8*mm)/2;rh=76*mm
 for j in range(6):
  idx=p*6+j
  if idx>=100:break
  x=17*mm+(j%2)*(cw+8*mm);y=h-40*mm-(j//2)*81*mm-rh
  cv.setStrokeColorRGB(.7,.76,.81);cv.setLineWidth(.6);cv.roundRect(x,y,cw,rh,3*mm)
  cv.setFillColorRGB(.09,.19,.29);cv.setFont('Helvetica',12)
  text=f'{idx+1}.  {problems[idx]}'
  assert pdfmetrics.stringWidth(text,'Helvetica',12)<cw-10*mm
  cv.drawString(x+5*mm,y+rh-12*mm,text)
  cv.setStrokeColorRGB(.86,.88,.9)
  for z in range(4):
   ly=y+rh-27*mm-z*10*mm;cv.line(x+5*mm,ly,x+cw-5*mm,ly)
  cv.setFont('Helvetica',10);cv.drawString(x+5*mm,y+7*mm,'x = __________________')
 cv.setFillColorRGB(.4,.45,.5);cv.setFont('KR',8);cv.drawCentredString(w/2,8*mm,'이름: ____________________');cv.showPage()
cv.save()
doc=fitz.open(out);assert len(doc)==17
for p in doc:assert abs(p.rect.width-w)<1 and abs(p.rect.height-h)<1
for n in [0,10,16]:doc[n].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(f'tmp/pdfs/equations-{n}.png')
print(out);print('Verified: 100 unique equations, 17 A4 pages.')
