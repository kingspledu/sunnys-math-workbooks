import random,os,json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz
from fractions import Fraction
os.makedirs('output/pdf',exist_ok=True);os.makedirs('tmp/pdfs',exist_ok=True)
pdfmetrics.registerFont(TTFont('KR',r'C:\Windows\Fonts\malgun.ttf'))
W,H=A4
names=['정수의 덧셈과 뺄셈','동류항끼리 계산하기','양변에 x가 있는 일차방정식','상수항이 양변에 있는 일차방정식','제곱근을 자연수로 나타내기']
lessons=[[
('정수와 부호','양의 정수는 1, 2, 3처럼 0보다 큰 수입니다.\n음의 정수는 -1, -2, -3처럼 0보다 작은 수입니다.'),
('1. 부호가 같으면','절댓값끼리 더하고, 공통된 부호를 붙입니다.\n예: (-4) + (-3) = -(4 + 3) = -7'),
('2. 부호가 다르면','절댓값이 큰 수에서 작은 수를 빼고,\n절댓값이 큰 수의 부호를 붙입니다.\n예: (-8) + 5 = -(8 - 5) = -3'),
('3. 뺄셈은 덧셈으로','빼는 수의 부호를 바꾸고 더합니다.\n예: 6 - (-2) = 6 + 2 = 8\n예: (-5) - 3 = (-5) + (-3) = -8'),
('확인하기','음수를 빼면 더하기가 됩니다. 괄호와 부호를 먼저 확인하세요.')],
[('동류항이란?','문자와 차수가 같은 항을 동류항이라고 합니다.\n12x, -25x, 34x는 서로 동류항입니다.\n상수항 15, -28, 42도 서로 모아서 계산합니다.'),
('1. 항의 부호까지 함께 보기','12x + 15 - 25x - 28 + 34x + 42에서\nx항은 12x, -25x, 34x이고 상수항은 15, -28, 42입니다.'),
('2. 같은 종류끼리 모으기','(12 - 25 + 34)x + (15 - 28 + 42)\n항의 위치를 바꿀 때 앞에 붙은 부호도 함께 옮깁니다.'),
('3. 정수 계산으로 마무리','(12 - 25 + 34)x = 21x\n15 - 28 + 42 = 29\n따라서 정리한 식은 21x + 29입니다.'),
('확인하기','x항과 상수항은 서로 더해 한 항으로 만들 수 없습니다.\n이 문제는 방정식이 아니므로 x의 값을 구하지 않습니다.')],
[('방정식의 모양','왼쪽에는 x항만, 오른쪽에는 x항과 상수항이 있습니다.\n예: 8x = 3x + 20'),
('1. 오른쪽 x항을 없애기','양변에서 3x를 똑같이 뺍니다.\n8x - 3x = 3x + 20 - 3x'),
('2. 동류항 계산하기','5x = 20\n항을 반대편으로 옮기는 이항은 양변에 같은 연산을 하는 것입니다.\n이항할 때는 그 항의 부호가 바뀝니다.'),
('3. 계수로 양변 나누기','양변을 5로 나누면 x = 4입니다.\n계수가 음수일 때도 양변을 그 계수로 나누면 됩니다.'),
('4. 대입하여 검산하기','왼쪽: 8 × 4 = 32\n오른쪽: 3 × 4 + 20 = 32\n양쪽 값이 같으므로 x = 4가 맞습니다.')],
[('방정식의 모양','양쪽 모두 x항과 상수항이 있습니다.\n예: 7x + 12 = 3x - 8'),
('1. x항을 왼쪽으로','양변에서 3x를 뺍니다.\n7x - 3x + 12 = -8\n따라서 4x + 12 = -8입니다.'),
('2. 상수항을 오른쪽으로','양변에서 12를 뺍니다.\n4x = -8 - 12\n따라서 4x = -20입니다.'),
('3. 계수로 양변 나누기','양변을 4로 나누면 x = -5입니다.\n한 번에 이항하면 7x - 3x = -8 - 12입니다.'),
('4. 대입하여 검산하기','왼쪽: 7 × (-5) + 12 = -23\n오른쪽: 3 × (-5) - 8 = -23\n주의: 이항할 때 각 항의 부호를 꼭 바꾸세요.')],
[('제곱과 제곱근','자연수를 자기 자신과 곱하는 것을 제곱이라고 합니다.\n예: 7 × 7 = 49이므로 7의 제곱은 49입니다.'),
('1. 근호의 뜻 이해하기','√49는 제곱해서 49가 되는 수 중 0 이상인 수를 뜻합니다.\n따라서 √49 = 7입니다.'),
('2. 어떤 수의 제곱인지 찾기','√144를 보면, 같은 수를 두 번 곱해서 144가 되는지 생각합니다.\n12 × 12 = 144이므로 √144 = 12입니다.'),
('3. 직접 확인하기','√289 = 17인지 확인해 봅시다.\n17 × 17 = 289이므로 답은 자연수 17입니다.'),
('헷갈리지 않기','√25의 값은 5입니다. -5나 ±5로 쓰지 않습니다.\n이 연습에서는 답이 2부터 20까지인 자연수만 나옵니다.\n같은 19문제를 순서만 바꾸어 세 번 연습합니다.')]]
def signed(n):return f'+ {n}' if n>=0 else f'- {-n}'
def term(a):return f'{a}x' if a!=1 else 'x'
def generate(seed,used):
 r=random.Random(seed);groups=[];ans=[]
 for g in range(4):
  ps=[];ss=[]
  while len(ps)<20:
   if g==0:
    a=r.randint(-12,12);b=r.choice([v for v in range(-12,13) if v]);op=r.choice(['+','-']);s=f'({a}) {op} ({b})';v=a+b if op=='+' else a-b
   elif g==1:
    co=[r.choice([-1,1])*r.randint(10,49) for _ in range(3)];cs=[r.choice([-1,1])*r.randint(10,49) for _ in range(3)]
    s=f'{co[0]}x {signed(cs[0])} {signed(co[1])}x {signed(cs[1])} {signed(co[2])}x {signed(cs[2])}';v=[sum(co),sum(cs)]
   else:
    a=r.randint(2,15);b=r.randint(2,15);x=r.choice([v for v in range(-10,11) if v]);k=(a-b)*x
    if a==b:continue
    if g==2:s=f'{term(a)} = {term(b)} {signed(k)}'
    else:
     c=r.choice([v for v in range(-30,31) if v]);d=k+c
     if d==0:continue
     s=f'{term(a)} {signed(c)} = {term(b)} {signed(d)}'
    assert Fraction(k,a-b)==x;v=x
   if s in used:continue
   used.add(s);ps.append(s);ss.append(v)
  groups.append(ps);ans.append(ss)
 return groups,ans
class Book:
 def __init__(self,path,label):self.c=canvas.Canvas(path,pagesize=A4);self.label=label;self.page=0;self.c.setTitle("Sunny's Math - "+label)
 def start(self,g,sub):
  self.page+=1;c=self.c;c.setFillColorRGB(.09,.19,.29);c.setFont('Helvetica',23);c.drawString(17*mm,H-19*mm,"Sunny's Math")
  c.setFont('KR',9);c.drawRightString(W-17*mm,H-18*mm,self.label)
  c.setFont('KR',13);c.drawString(17*mm,H-31*mm,f'{g+1}. {names[g]}')
  c.setFont('KR',9);c.drawString(17*mm,H-39*mm,sub)
 def end(self):
  c=self.c;c.setFont('KR',8);c.setFillColorRGB(.4,.45,.5);c.drawString(17*mm,9*mm,'이름: ____________________');c.drawRightString(W-17*mm,9*mm,str(self.page));c.showPage()
 def explain(self,g):
  self.start(g,'개념과 풀이 방법 | 예제를 따라 읽고 계산해 보세요.');y=H-55*mm
  for title,body in lessons[g]:
   c=self.c;c.setFillColorRGB(.09,.19,.29);c.setFont('KR',12);c.drawString(18*mm,y,title);y-=8*mm
   c.setFont('KR',10.5)
   for line in body.split('\n'):c.drawString(18*mm,y,line);y-=6.4*mm
   y-=8*mm
  assert y>20*mm;self.end()
 def exercise(self,g,items,start=0,sub='직접 풀어 보세요. 풀이 과정을 아래 공간에 쓰세요.'):
  self.start(g,sub);c=self.c
  for j,s in enumerate(items):
   top=H-(49+j*45)*mm;bottom=top-41*mm
   c.setStrokeColorRGB(.76,.8,.84);c.setLineWidth(.5);c.roundRect(17*mm,bottom,W-34*mm,41*mm,2*mm)
   c.setFillColorRGB(.09,.19,.29);c.setFont('KR',13)
   t=f'{start+j+1:02d}.  {s}'+(' = ' if g in [0,1,4] else '')
   assert pdfmetrics.stringWidth(t,'KR',13)<W-46*mm
   if g==4:
    c.drawString(23*mm,top-10*mm,f'{start+j+1:02d}.')
    # draw radical with an overbar extending across the entire radicand
    xx=37*mm;yy=top-10*mm;n=s
    c.drawString(xx,yy,'√');rw=pdfmetrics.stringWidth(n,'KR',13);c.drawString(xx+9,yy,n);c.setStrokeColorRGB(.09,.19,.29);c.line(xx+8,yy+12,xx+10+rw,yy+12);c.drawString(xx+rw+19,yy,'=')
   else:c.drawString(23*mm,top-10*mm,t)
   c.setStrokeColorRGB(.9,.91,.93)
   for z in [23,33]:c.line(23*mm,top-z*mm,W-23*mm,top-z*mm)
  self.end()
 def save(self):self.c.save()
used=set();audit={}
for num in [1,2]:
 groups,answers=generate(1800+num,used);path=f'output/pdf/Sunnys_Math_단계별연습_{num}부.pdf';b=Book(path,f'수업용 {num}부')
 for g in range(5):
  b.explain(g)
  if g<4:
   for k in range(0,20,5):b.exercise(g,groups[g][k:k+5],k)
  else:
   for repeat in range(3):
    roots=list(range(2,21));random.Random(num*100+repeat).shuffle(roots)
    for k in range(0,19,5):b.exercise(g,[str(v*v) for v in roots[k:k+5]],k,f'{repeat+1}회차 | 근호를 계산하여 자연수로 나타내세요.')
 b.save();assert b.page==33;audit[str(num)]={'problems':groups,'answers':answers}
groups,answers=generate(1900,used);b=Book('output/pdf/Sunnys_Math_숙제_5유형.pdf','숙제')
for g in range(5):
 items=groups[g][:5] if g<4 else [str(x*x) for x in random.Random(1999).sample(range(2,21),5)]
 b.exercise(g,items)
b.save();assert b.page==5
json.dump(audit,open('tmp/pdfs/math-audit.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
files=[f'output/pdf/Sunnys_Math_단계별연습_{n}부.pdf' for n in [1,2]]+['output/pdf/Sunnys_Math_숙제_5유형.pdf']
for idx,path in enumerate(files):
 d=fitz.open(path)
 for p in d:
  assert abs(p.rect.width-W)<1 and abs(p.rect.height-H)<1
  for block in p.get_text('blocks'):
   assert block[0]>=0 and block[2]<=W+1 and block[1]>=0 and block[3]<=H+1
 indices=[0,1,5,6,10,15,20,21,32] if idx<2 else list(range(5))
 thumbs=[]
 for n in indices:
  pm=d[n].get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False);thumbs.append((n,pm))
 from PIL import Image,ImageDraw
 sheet=Image.new('RGB',(3*400,((len(thumbs)+2)//3)*570),'#dddddd')
 for j,(n,pm) in enumerate(thumbs):
  im=Image.frombytes('RGB',[pm.width,pm.height],pm.samples);sheet.paste(im,((j%3)*400,(j//3)*570));ImageDraw.Draw(sheet).text(((j%3)*400+5,(j//3)*570+550),f'page {n+1}',fill='black')
 sheet.save(f'tmp/pdfs/review-{idx}.png');print(path,len(d))
