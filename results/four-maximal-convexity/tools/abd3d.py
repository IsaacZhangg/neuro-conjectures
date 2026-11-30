import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from fractions import Fraction as F
from exact3d import code3
from codes import *
h=F(1,2)
# each inequality: ((ax,ay,az), b) meaning ax*x+ay*y+az*z < b
A=[((-1,0,0),1),((0,-1,0),1),((0,0,-1),1),((0,0,1),h),((1,1,0),13)]
U={
 'a':A,
 'c':A+[((0,1,0),1)],
 'e':A+[((1,0,0),1),((0,F(1,10),1),F(3,5))],
 'f':[((-1,0,0),1),((1,0,0),1),((0,-1,0),1),((0,1,0),1),((0,0,-1),1),((0,0,1),F(21,2))],
 'b':[((-1,-1,-1),-9),((1,1,1),11),((-1,0,0),1),((0,-1,0),1),((0,0,-1),1)],
}
U['d']=U['b']+[((-F(28,100),-F(1,10),-1),-F(88,100))]
C=code3(U)
T=parse('abcd,acef,abe,bdf,abd,ab,ac,ae,bd,a,f')
print(show_code(C)); print('match',C==T, 'extra',[show(c) for c in C-T],'missing',[show(c) for c in T-C])
