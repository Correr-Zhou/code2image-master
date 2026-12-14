"""Bent plywood backs, sprung upholstery and cast arm standards in the vacated house."""
import numpy as np
from space import front
from marks import sample
def seating(p,detail):
    rng=p.rng
    for row,(y,base) in enumerate([(-94,-80),(-159,-77),(-210,-72)]):
        for k,x in enumerate(range(-388+row%2*24,389,50)):
            z0=base+rng.uniform(-.62,.62)
            def T(a):
                u,z=a.T
                return np.stack([x+u,y-8+.0038*u*u+.062*(z-42),z0+z],1)
            xy=p.project(T(np.array([[0,31]])))[0]
            if xy[0]<-200*p.S or xy[0]>p.w+200*p.S:continue
            back='M-18 11 Q-20.3 17 -20.9 31.6 L-20.2 45.5 Q-19.9 52.7 -17.2 55 Q-12.3 58.2 -4 59.0 Q4.5 60.3 11.3 58.0 Q18.5 56.9 19.6 51.5 Q21.2 44.0 20.8 34 L19.6 13Z'
            b=p.piece(T,back,39+3*row,75,8)
            if detail:chair_surface(b,k,row)
            b.done()
            if detail:arm_rest(p,x,y,z0)

def chair_surface(b,index,row):
    # Light on the worn welt and shoulders dies away into the upholstered central field.
    base=44+5*row+(index%3)*2
    b.plane('M-21 18 Q-22 43 -19 52.2 Q-17 57 -3 59.15 Q8 60.55 16.5 56.1 Q21.5 52.6 20 42 L17.8 39.0 Q19 52 14.4 53.9 Q2.8 59.3 -12.8 54.4 Q-19.5 52.7 -18.7 41.25 L-18 24Z',base+18)
    b.plane('M-17.4 44.7 Q-18 51.6 -13.0 53.15 Q1.7 58.2 14.2 53.7 Q16.6 52.8 16.8 49.2 Q9.3 53.35 4.35 52.65 Q-5.25 52.35 -15 49.7Z',base+7)
    b.mark('M-20.2 44.3 Q-20.75 53.25 -16 55.3 Q-8.6 59.1 .4 59.2',base+39,1.22)
    b.mark('M1.85 59.2 Q9.45 59.8 15.75 56.8',base+31,.83)
    b.mark('M-18.2 35.2 Q-19.1 44.6 -18.3 49.6 Q-18.15 53.75 -12.25 55.15',base-18,1.4)
    b.mark('M-18.85 33.4 Q-19.7 45.55 -18.95 50.1',base+19,.7)
    b.mark('M-13.5 55.2 Q.5 60 13.7 55',base-15,.9)
    b.mark('M15 54.5 Q18.5 52.7 18.4 44.55',base+14,.8)
    # In this view the backs face the viewer; their ornamental veneer has a spare inlaid cartouche.
    b.mark('M-13.35 46.0 Q-5.5 45.1 -1.7 47.25 Q.2 48.3 0 49.2 Q-2 49.9 -2.1 48.65',base+13,.76)
    b.mark('M-.1 47.5 Q3.7 44.9 12.65 46.1',base+12,.76)
    b.hatch(165,71,7.2,9,.64).hatch(70,8,5,7,1.4)
def arm_rest(p,x,y,z):
    # Curved cheek of the cast standard with a wooden grip laid toward the stage.
    def arm(a):
        s,h=a.T
        return np.stack([s*0+x-23.0,y+s,z+h],1)
    path='M-13 9 Q-12 16 -11.7 24 L-13.1 26 Q-15 27 -14.2 29 L-12.0 30.3 Q-6.2 32.15 7.3 32.8 Q13.4 32.9 14.15 30.5 Q14.4 28.8 11.3 28.0 L7.15 28.1 Q7.9 24.8 4.4 21 L-6.5 12.5 -7.8 9.2Z'
    b=p.piece(arm,path,49,46,5)
    b.plane('M-14 28 Q-10 32 6.75 32.9 L12.3 32.5 13.7 31.1 Q1.5 31.9 -11.6 28Z',87)
    b.mark('M-10 26.5 Q5.9 26.1 -4.6 17.1 L-9.4 14.2 Q-5.8 20.4 -5.6 22 Q-6.2 24.15 -8.1 23.3',26,1.25)
    b.mark('M-9.75 25.0 Q-3.75 27.0 -3.55 23.1',95,.87)
    b.done()
