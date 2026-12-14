"""Original nib/brush shapes for the inspector, built around the solved joints."""
from ink import nib,sliver
from math import cos,sin,pi
def draw(g,arm,far,leg,near,white,black):
 ink=black;paper=white
 def cut(path):g.path(path,paper)
 def shadow(path):g.path(path,ink)
 # The two trouser legs grow from under the coat, first the receding then the near leg.
 for i,(hip,knee,ankle) in enumerate((leg,near)):
  x,y=knee;u,v=ankle
  path=f'M{hip[0]-10} -92 Q{hip[0]+4} -96 {hip[0]+12} -85 L{x+8} {y-4} Q{x+9} {y} {x+7} {y+6} L{u+5} {v+1} Q{u-1} {v+4} {u-8} {v-1} L{x-9} {y+1} Q{x-11} {y-7} {x-10} {y-11} Z'
  shadow(path)
  cut(f'M{hip[0]+3} -79 Q{x+6} {y-9} {x+6} {y-4} l-3 8 6 -5 -2 5 -7 5 3 -9Z')
  cut(f'M{x-5} {y+8} Q{u-4} {v-7} {u-6} {v+1} l-3 -2 {x-u+1} {y-v+4}Z')
  cut(f'M{x+3} {y+5} l-10 9 8 -5 -6 9 8 -8Z')
  shadow(f'M{u-8} {v-2} q7 4 13 0 l3 5 q4 2 10 2 q5 2 4 6 q-8 2 -31 0 q-2 -4 1 -13Z')
  cut(f'M{u-5} {v-1} l10 1 -4 2 -7 -1Z')
  cut(f'M{u+3} {v+4} q4 -2 8 1 l7 2 -9 1Z')
  g.path(f'M{u-8} {v+9} q15 2 27 1','none',paper,.8)
  for j in range(5):sliver(g,(x-5+j*1.2,y+8-j),(x-5+j*1.1,y+13-j),.53,paper)
 # Far wrist hangs alongside hip; the short dark service key and its ring stay behind the coat.
 shadow('M-17 -147 Q-27 -140 -29 -126 L-34 -111 Q-33 -104 -23 -89 L-20 -84 -13 -86 -15 -95 -21 -112 -13 -127Z')
 cut('M-22 -144 Q-27 -132 -28 -121 L-31 -111 -27 -115 -30 -106 -25 -110 -23 -126Z')
 cut('M-23 -99 l5 7 6 2 -2 5 -5 1 -5 -4 -2 -7Z')
 g.path('M-17 -85 q8 0 4 8 q-4 4 -7 -1 q-3 -5 3 -7','none',paper,.8)
 cut('M-17 -77 l1 8 2 2 1 -1 1 1 0 2 -5 0 -2 -11Z')
 # Double-breasted work coat, lapels and rolled collar. The near sleeve interrupts its front.
 shadow('M-12 -153 Q-26 -149 -25 -134 L-23 -119 -25 -108 -28 -94 -33 -77 Q-29 -74 -17 -73 L-3 -70 15 -76 12 -91 7 -109 8 -140 3 -151Z')
 cut('M-17 -148 Q-25 -145 -26 -137 L-26 -129 -23 -133 -23 -122 -20 -132 -17 -136 -14 -146Z')
 cut('M-24 -108 Q-24 -94 -31 -80 L-29 -77 -25 -79 -22 -94 -18 -102 -22 -100Z')
 cut('M-23 -98 l10 -2 -1 2 -10 3 -2 -1Z')
 cut('M-24 -78 q9 3 17 3 l13 -2 -7 3 -11 1Z')
 cut('M-6 -150 l10 4 -1 4 -7 9 1 -8 -8 -4Z')
 cut('M-9 -137 l-3 5 1 -11 -4 -3 4 -1Z')
 cut('M-11 -126 q5 1 9 0 l-1 2 -7 0Z')
 for i in range(3):g.ellipse(-8+i*1.1,-119+i*10,.90,1.2,paper)
 for i in range(12):
  y=-144+i*2.4;sliver(g,(-21+(i%3)*.3,y+3),(-17+i*.23,y-2),.52,paper)
 # Render the near shoulder through a full cloth-wrapped elbow to the cuff.
 ex,ey=arm[1];wx,wy=arm[2]
 shadow(f'M-4 -148 Q2 -153 7 -145 Q10 -141 10 -132 L{ex+5} {ey-5} Q{ex+14} {ey+1} {wx-3} {wy-5} L{wx+2} {wy-3} {wx-1} {wy+4} Q17 -102 {ex-3} {ey+6} Q1 -107 0 -116 L-6 -135 Q-9 -144 -4 -148Z')
 cut('M-4 -147 Q2 -148 4 -141 L5 -130 7 -122 6 -117 8 -113 6 -111 2 -116 -1 -129 0 -132 -3 -136Z')
 cut(f'M{ex-2} {ey+1} q6 6 15 7 l10 1 -2 2 -12 -2 -10 -5Z')
 cut('M10 -116 l4 4 -7 1 10 1 -7 3 2 -2 -8 -2Z')
 cut('M29 -108 l4 -1 1 2 -3 7 -3 -1Z')
 for j in range(6):sliver(g,(4+j*.5,-136+j*2.9),(7+j*.48,-133+j*2.9),.63,paper)
 # Brass flashlight handle behind the fingers; slightly bell-shaped shade tapers into the grip.
 shadow('M34 -106 l12 -1 4 1 2 -3 7 2 -3 16 -5 1 -4 -5 -14 -5Z')
 cut('M36 -106 l9 -1 4 2 -3 1 -10 -1Z')
 cut('M43 -99 l5 1 4 4 -3 -1Z')
 cut('M50 -105 l3 -3 5 1 -2 2 -4 -1Z')
 cut('M55 -106 Q62 -106 60 -99 Q58 -91 54 -90 Q51 -91 52 -95 Q52 -101 55 -106Z')
 shadow('M55 -103 q1 -2 3 -2 l-4 12 -1 -1Z')
 # Glove finger pads wrap onto the handle while the thumb crosses its upper surface.
 cut('M31 -106 q2 -4 5 -3 l3 1 3 2 -1 2 -5 -2 -1 1 4 2 -1 1 -4 -1 3 2 -2 1 -2 -1 -2 1 -2 -2Z')
 # Back of neck and collar turn under the ear.
 shadow('M-9 -163 l13 2 2 8 4 4 -6 6 -11 -6Z')
 cut('M-7 -159 l5 6 6 3 -1 2 -5 -1 -7 -7Z')
 cut('M-9 -153 l8 6 3 2 -4 4 -10 -8Z')
 # Downward-angled near profile with an inked socket, folded ear, nose base and jaw shadow.
 shadow('M-13 -180 Q-5 -186 7 -181 L12 -177 12 -173 11 -171 13 -168 13 -166 18 -161 18 -159 14 -159 14 -156 12 -155 13 -153 11 -152 10 -149 4 -149 -1 -153 -7 -155 -10 -161 -12 -168Z')
 cut('M-6 -176 Q3 -179 11 -174 L9 -171 3 -171 1 -168 4 -166 7 -168 10 -168 12 -165 17 -161 16 -160 11 -160 10 -159 12 -157 10 -156 7 -157 10 -155 12 -155 10 -152 7 -151 3 -154 -1 -158 -3 -162 -5 -164 -6 -162 -8 -164 -9 -168 -8 -171 -5 -171 -3 -168 -3 -173Z')
 shadow('M2 -170 l4 -2 5 0 -3 2 -3 1Z');shadow('M7 -167 l4 -1 -2 2Z')
 shadow('M-1 -165 l3 2 4 1 -3 0 2 3 -4 -3Z');shadow('M11 -161 l3 0 -2 1Z')
 shadow('M-7 -169 q2 -1 3 2 l-1 3 -1 -2 -1 -1Z')
 cut('M-10 -170 q-2 4 1 8 l1 2 -3 -3 -1 -5Z')
 for i in range(6):sliver(g,(3+i*.85,-156+i*.42),(4+i*.72,-154+i*.4),.40,ink)
 # Peaked transit cap with folded crown, polished visor, blank brass shield and chin strap.
 shadow('M-18 -187 Q-9 -194 1 -193 L12 -189 16 -184 14 -179 Q18 -177 23 -176 L24 -174 Q18 -172 11 -174 L-9 -175 -15 -177 -17 -180Z')
 cut('M-18 -187 Q-8 -195 1 -192 L11 -189 15 -185 8 -187 1 -187 -3 -185 -13 -184 -16 -181Z')
 cut('M-14 -182 q9 -2 19 -2 l8 3 -2 1 -9 -2 -14 2Z')
 cut('M-13 -178 Q0 -182 13 -178 L20 -176 22 -175 14 -175 6 -177 -6 -177Z')
 cut('M6 -184 l3 0 1 3 -2 1 -2 -1Z')
 for i in range(8):sliver(g,(-12+i*1.4,-187-i*.16),(-10+i*1.4,-188-i*.17),.45,ink)
