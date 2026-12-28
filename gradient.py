#!/usr/bin/env python3
import argparse,json,sys
def gradient(colors,angle=135,kind="linear"):
    stops=", ".join(colors)
    css=f"background: radial-gradient(circle, {stops});" if kind=="radial" else f"background: linear-gradient({angle}deg, {stops});"
    svg_stops="".join(f'<stop offset="{i/(len(colors)-1)*100:.0f}%" stop-color="{c}"/>' for i,c in enumerate(colors))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">{svg_stops}</linearGradient></defs><rect width="1200" height="630" fill="url(#g)"/></svg>'
    return {"css":css,"colors":colors,"angle":angle,"kind":kind,"svg":svg}
def main():
    a=argparse.ArgumentParser();a.add_argument("colors",nargs="+");a.add_argument("--angle",type=int,default=135);a.add_argument("--kind",default="linear",choices=["linear","radial"]);a.add_argument("--svg",help="save SVG to file");x=a.parse_args();r=gradient(x.colors,x.angle,x.kind)
    if x.svg:open(x.svg,"w").write(r.pop("svg"))
    print(json.dumps(r,indent=2));return 0
if __name__=="__main__":sys.exit(main())
