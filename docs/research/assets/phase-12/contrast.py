"""Print WCAG contrast ratios for selected concept text and background fills."""
import math

def luminance(rgb):
    channels = [int(rgb[i:i+2],16)/255 for i in (0,2,4)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
    return math.fsum(v*w for v,w in zip(linear,(.2126,.7152,.0722)))

print("foreground,background,ratio")
for pair in ["112F32 FFFFFF","435E62 FFFFFF","086252 FFFFFF","FFFFFF 112F32",
             "AFEBCB 112F32","FFFFFF 086252","086252 E1F3EC","913915 FCE9D8",
             "112F32 F1F5F2","435E62 F1F5F2"]:
    fg,bg = pair.split()
    lo,hi = sorted(map(luminance,(fg,bg)))
    print(f"#{fg},#{bg},{(hi+.05)/(lo+.05):.3f}")
