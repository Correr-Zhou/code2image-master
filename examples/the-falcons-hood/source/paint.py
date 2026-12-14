from pathlib import Path
import sys,subprocess
from composition import *
def main():
    folder=Path(__file__).resolve().parent
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'final.png').resolve()
    rough='--construction' in sys.argv
    panel=Panel(not rough)
    if rough:construction(panel)
    else:
        from finish import paint
        paint(panel)
    svg=out.with_suffix('.svg') if rough else folder/'the-falcons-hood.svg'
    panel.save(svg)
    subprocess.run(['node',str(folder/'render.cjs'),str(svg),str(out),'960' if rough else str(params['width'])],check=True)
    if not rough:
        subprocess.run(['node',str(folder/'finish-panel.cjs'),str(out),str(params['panel_tooth']),str(params['pigment_seed'])],check=True)
if __name__=='__main__':main()
