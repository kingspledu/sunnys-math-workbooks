import os,random,math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
import fitz
from PIL import Image,ImageDraw
out='output/pdf/Sunnys_Math_Square_and_Cube_Roots_English.pdf'
os.makedirs('output/pdf',exist_ok=True);os.makedirs('tmp/pdfs',exist_ok=True)
W,H=A4;c=canvas.Canvas(out,pagesize=A4);c.setTitle("Sunny's Math | Square Roots and Cube Roots");page=0
ink=(.09,.19,.29)
def start(title,sub):
 global page
 page+=1;c.setFillColorRGB(*ink);c.setFont('Helvetica',24);c.drawString(17*mm,H-20*mm,"Sunny's Math")
 c.setFont('Helvetica-Bold',16);c.drawString(17*mm,H-33*mm,title);c.setFont('Helvetica',10);c.drawString(17*mm,H-41*mm,sub)
def end():
 c.setFont('Helvetica',8);c.setFillColorRGB(.4,.45,.5);c.drawString(17*mm,9*mm,'Name: __________________________');c.drawRightString(W-17*mm,9*mm,str(page));c.showPage()
def root(x,y,n,degree=2,size=22):
 c.setStrokeColorRGB(*ink);c.setFillColorRGB(*ink);c.setLineWidth(.9);p=c.beginPath();p.moveTo(x,y+size*.35);p.lineTo(x+size*.15,y+size*.43);p.lineTo(x+size*.30,y-size*.08);p.lineTo(x+size*.52,y+size*.95)
 width=c.stringWidth(str(n),'Helvetica',size);p.lineTo(x+size*.66+width,y+size*.95);c.drawPath(p)
 c.setFont('Helvetica',size);c.drawString(x+size*.63,y,str(n))
 if degree==3:c.setFont('Helvetica',size*.42);c.drawString(x+size*.04,y+size*.7,'3')
 return x+size*.66+width

def lesson(title,sub,blocks):
 start(title,sub);y=H-58*mm
 for heading,lines in blocks:
  c.setFillColorRGB(*ink);c.setFont('Helvetica-Bold',12);c.drawString(18*mm,y,heading);y-=8*mm
  c.setFont('Helvetica',11)
  for line in lines:
   assert c.stringWidth(line,'Helvetica',11)<W-36*mm
   c.drawString(18*mm,y,line);y-=6.5*mm
  y-=9*mm
 assert y>20*mm;end()
lesson('1. Squares and Square Roots','Learning goal: understand how squaring and taking a square root are connected.',[
('What does it mean to square a number?',['To square a number, multiply it by itself. The small raised 2 means "square."','Example: 7 squared = 7 x 7 = 49. It does not mean 7 x 2.']),
('A square has two equal dimensions.',['A square with side length 7 units has area 7 x 7 = 49 square units.','If you know the area, a square root helps you find the side length.']),
('A square root reverses squaring.',['The square root of 49 is 7 because 7 x 7 = 49.','A perfect square is the square of an integer.','Examples of perfect squares: 4, 9, 16, 25, 36, 49, 64, 81 and 100.']),
('How to read the notation',['The root sign is called a radical sign.','The number under the sign is called the radicand.','For a square root, the index is 2, but we usually leave the 2 out.']),
('Think about it',['If a square has area 144 square units, what is its side length?','Since 12 x 12 = 144, the side length is 12 units.'])])
lesson('2. How to Find a Square Root','Use a multiplication fact, then check your answer.',[
('Step 1: Ask the right question.',['For the square root of 196, ask: "Which nonnegative number times itself is 196?"']),
('Step 2: Find a matching square.',['Try 14: 14 x 14 = 196. The matching number is 14.']),
('Step 3: Write the answer and check.',['The square root of 196 is 14.','Check: 14 x 14 = 196. Your answer is correct.']),
('The principal square root',['Both 5 x 5 and (-5) x (-5) equal 25.','However, the square root symbol asks for the principal square root.','For a positive number, the principal square root is positive.','So the square root of 25 is 5, not -5 and not "plus or minus 5."']),
('A root expression is different from an equation.',['Simplify the square root of 25: the answer is 5.','Solve x squared = 25: there are two solutions, x = 5 and x = -5.','In this workbook, you simplify root expressions.'])])
lesson('3. Cubes and Cube Roots','Learning goal: connect three equal factors with a cube root.',[
('What does it mean to cube a number?',['To cube a number, multiply three copies of that number.','Example: 4 cubed = 4 x 4 x 4 = 64. It does not mean 4 x 3.']),
('A cube has three equal dimensions.',['A cube with side length 4 units has volume 4 x 4 x 4 = 64 cubic units.','If you know the volume, a cube root helps you find the side length.']),
('A cube root reverses cubing.',['The cube root of 64 is 4 because 4 x 4 x 4 = 64.','A perfect cube is the cube of an integer.','Examples of perfect cubes: 8, 27, 64, 125, 216, 343, 512 and 729.']),
('Read the small index carefully.',['A small 3 beside the radical sign means "cube root."','It tells you to look for three equal factors.','Without a written index, the radical sign means square root.']),
('Think about it',['A cube has volume 125 cubic units. What is its side length?','Since 5 x 5 x 5 = 125, its side length is 5 units.'])])
lesson('4. How to Find a Cube Root','Use three equal factors, then multiply to check.',[
('Step 1: Read the index.',['An index of 3 tells you to find a cube root, not a square root.']),
('Step 2: Ask the right question.',['For the cube root of 1728, ask: "Which number cubed is 1728?"']),
('Step 3: Find three equal factors.',['Try 12: first calculate 12 x 12 = 144.','Then calculate 144 x 12 = 1728.']),
('Step 4: State and check the answer.',['The cube root of 1728 is 12.','Check: 12 x 12 x 12 = 1728.']),
('Watch out for a common mistake.',['Taking a cube root does not mean dividing the radicand by 3.','For example, 27 divided by 3 is 9, but the cube root of 27 is 3.','Only 3 x 3 x 3 equals 27.']),
('A useful extra fact',['A negative number can have a negative real cube root.','For example, the cube root of -8 is -2 because (-2) x (-2) x (-2) = -8.','The practice questions here use positive radicands only.'])])
start('5. Compare the Two Root Types','Read the index before you start. The same radicand can give different answers.')
y=H-65*mm
c.setFont('Helvetica-Bold',12);c.drawString(18*mm,y,'Square root: look for TWO equal factors.');y-=18*mm
xx=root(20*mm,y,64);c.setFont('Helvetica',18);c.drawString(xx+10,y,'= 8');c.setFont('Helvetica',11);c.drawString(85*mm,y,'because 8 x 8 = 64.');y-=28*mm
c.setFont('Helvetica-Bold',12);c.drawString(18*mm,y,'Cube root: look for THREE equal factors.');y-=18*mm
xx=root(20*mm,y,64,3);c.setFont('Helvetica',18);c.drawString(xx+10,y,'= 4');c.setFont('Helvetica',11);c.drawString(85*mm,y,'because 4 x 4 x 4 = 64.');y-=28*mm
for title,lines in [('Your solving checklist',['1. Read the index: square root or cube root?','2. Find the number whose square or cube matches the radicand.','3. Write the natural-number answer.','4. Multiply to check your answer.']),('Practice directions',['The next pages contain 19 square roots and 19 cube roots.','Every answer is a natural number from 2 through 20.','Each answer appears once in each section, in a shuffled order.','Show a multiplication check in the space below each question.'])]:
 c.setFont('Helvetica-Bold',12);c.drawString(18*mm,y,title);y-=9*mm;c.setFont('Helvetica',11)
 for t in lines:c.drawString(18*mm,y,t);y-=7*mm
 y-=10*mm
end()
sets=[]
for degree in [2,3]:
 nums=list(range(2,21));random.Random(2100+degree).shuffle(nums);sets.append(nums)
 for offset in range(0,19,5):
  start('Square Root Practice' if degree==2 else 'Cube Root Practice','Simplify each expression. Show your multiplication check.');
  for j,n in enumerate(nums[offset:offset+5]):
   idx=offset+j+1;top=H-(50+j*45)*mm;c.setStrokeColorRGB(.75,.8,.84);c.setLineWidth(.5);c.roundRect(17*mm,top-41*mm,W-34*mm,41*mm,2*mm)
   c.setFillColorRGB(*ink);c.setFont('Helvetica',12);c.drawString(23*mm,top-12*mm,f'{idx:02d}.');xx=root(38*mm,top-13*mm,n**degree,degree,18);c.setFont('Helvetica',17);c.drawString(xx+12,top-13*mm,'= __________')
   c.setFont('Helvetica',10);c.drawString(23*mm,top-25*mm,'Check:');c.setStrokeColorRGB(.87,.89,.91);c.line(40*mm,top-26*mm,W-23*mm,top-26*mm);c.line(23*mm,top-35*mm,W-23*mm,top-35*mm)
  end()
for degree,nums in zip([2,3],sets):
 start('Answer Key: '+('Square Roots' if degree==2 else 'Cube Roots'),'Check your work after completing the practice pages.')
 for j,n in enumerate(nums):
  yy=H-(55+j*10.5)*mm;c.setFillColorRGB(*ink);c.setFont('Helvetica',10.5);check=' x '.join([str(n)]*degree);c.drawString(19*mm,yy,f'{j+1:02d}.   Answer: {n}     |     Check: {check} = {n**degree}')
 end()
c.save();assert page==15
D=fitz.open(out);assert len(D)==15
for p in D:
 for b in p.get_text('blocks'):assert b[0]>=0 and b[2]<W+1 and b[1]>=0 and b[3]<H+1
sheet=Image.new('RGB',(1200,1710),'#ddd')
for k,n in enumerate([0,1,2,3,4,5,9,13,14]):
 pm=D[n].get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False);im=Image.frombytes('RGB',(pm.width,pm.height),pm.samples);sheet.paste(im,((k%3)*400,(k//3)*570))
sheet.save('tmp/pdfs/roots-english-review.png')
print(out);print('15 A4 pages; 38 questions; answers 2-20 each used once per root type.')
