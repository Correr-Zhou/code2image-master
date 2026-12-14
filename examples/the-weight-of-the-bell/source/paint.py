"""Generate the editable ink plate from the original geometry and pen paths."""
from construction import *
from tower import sky,masonry,truss,platform
from metal import swing_marks,wheel,headstock,casting
from ringer import rope_work,worker
def draw():
 g=Page()
 sky(g);masonry(g);truss(g);swing_marks(g);wheel(g);headstock(g);casting(g)
 platform(g);rope_work(g);worker(g)
 return g.svg()
if __name__=='__main__':
 target=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('artwork.svg')
 target.write_text(draw())
