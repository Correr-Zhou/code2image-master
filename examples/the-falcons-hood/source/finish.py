from composition import *
from shop import workshop,wood,tools_on_bench
from apprentice import jerkin,profile,yoke,sleeve_paint
from peregrine import perch,peregrine
from stitch import sewing
def paint(s):
    workshop(s)
    sleeve_paint(s,True)
    jerkin(s);profile(s);yoke(s)
    wood(s)
    # Shallow cast of the raised leather and fingertips reaches the rear of the top.
    shadow=[cast(q) for q in [(504,405,54),(539,340,68),(555,339,70),(581,381,74),(591,391,71),(574,410,64),(533,418,57)]]
    worldpoly(s,shadow,'#8f7351')
    tools_on_bench(s)
    perch(s);peregrine(s)
    sleeve_paint(s,False);sewing(s)
