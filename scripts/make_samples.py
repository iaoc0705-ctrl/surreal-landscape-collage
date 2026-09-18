from PIL import Image, ImageDraw, ImageFilter
import random, math, os

OUT = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets')
os.makedirs(OUT, exist_ok=True)
W, H = 1024, 1280

def paper(base, seed):
    random.seed(seed)
    im = Image.new('RGB', (W,H), base)
    px = im.load()
    for y in range(H):
        for x in range(W):
            n = random.randint(-7,7)
            r,g,b = px[x,y]
            px[x,y] = (max(0,min(255,r+n)), max(0,min(255,g+n)), max(0,min(255,b+n)))
    return im.filter(ImageFilter.GaussianBlur(0.35))

def poly(layer, pts, fill, outline=None, width=2):
    d = ImageDraw.Draw(layer)
    d.polygon(pts, fill=fill)
    if outline: d.line(pts+[pts[0]], fill=outline, width=width, joint='curve')

def shadowed(base, pts, fill, shadow=(0,0,0,38), offset=(18,20)):
    sh = Image.new('RGBA',(W,H),(0,0,0,0)); poly(sh,[(x+offset[0],y+offset[1]) for x,y in pts],shadow)
    sh=sh.filter(ImageFilter.GaussianBlur(14)); base.alpha_composite(sh); poly(base,pts,fill)

def sample_coast():
    im=paper((221,216,198),11).convert('RGBA')
    # sky bands
    d=ImageDraw.Draw(im); d.rectangle((0,0,W,570),fill=(196,207,199,255)); d.rectangle((0,420,W,700),fill=(176,194,190,255))
    # distant sea and foreground
    poly(im,[(0,720),(1024,650),(1024,1280),(0,1280)],(88,128,132,255))
    poly(im,[(0,875),(270,790),(560,860),(1024,760),(1024,1280),(0,1280)],(194,169,126,255))
    # floating island cutout
    island=[(145,535),(300,470),(520,500),(700,610),(570,690),(325,665)]
    shadowed(im,island,(107,135,120,255))
    poly(im,[(220,575),(325,500),(510,520),(600,585),(470,620),(300,615)],(212,190,143,255))
    # miniature sea inside island
    poly(im,[(325,565),(430,535),(540,560),(470,602),(355,597)],(84,125,134,255))
    # paper seam
    ImageDraw.Draw(im).line(island+[island[0]], fill=(76,79,73,180), width=3, joint='curve')
    im.convert('RGB').save(os.path.join(OUT,'surreal-collage-coast.png'))

def sample_mountain():
    im=paper((204,205,194),22).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,470),fill=(191,202,197,255)); d.rectangle((0,470,W,820),fill=(155,172,163,255))
    poly(im,[(0,1000),(170,670),(370,810),(590,500),(860,790),(1024,680),(1024,1280),(0,1280)],(81,98,89,255))
    poly(im,[(0,1060),(300,790),(470,920),(700,760),(1024,940),(1024,1280),(0,1280)],(173,154,121,255))
    # giant aperture revealing tiny mountain valley
    aperture=[(245,430),(510,300),(790,455),(735,760),(420,830),(235,690)]
    shadowed(im,aperture,(213,205,180,255),offset=(16,18))
    poly(im,[(320,500),(500,390),(690,500),(655,675),(470,740),(310,650)],(117,143,139,255))
    poly(im,[(320,650),(470,535),(655,675),(470,740)],(185,159,119,255))
    poly(im,[(350,555),(505,430),(610,540),(500,590)],(83,110,102,255))
    d=ImageDraw.Draw(im); d.arc((300,470,730,785),25,155,fill=(104,90,76,150),width=4)
    im.convert('RGB').save(os.path.join(OUT,'surreal-collage-mountain.png'))

def sample_desert():
    im=paper((214,199,177),33).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,500),fill=(203,189,177,255)); d.rectangle((0,500,W,770),fill=(218,184,137,255))
    poly(im,[(0,690),(200,600),(430,680),(660,550),(1024,650),(1024,1280),(0,1280)],(177,123,84,255))
    poly(im,[(0,850),(270,750),(500,820),(740,700),(1024,780),(1024,1280),(0,1280)],(133,92,69,255))
    # suspended river ribbon and inset sky
    ribbon=[(140,610),(340,550),(580,620),(840,510),(920,585),(660,710),(420,665),(210,735)]
    shadowed(im,ribbon,(184,151,116,255),offset=(14,17))
    poly(im,[(250,625),(400,575),(555,635),(770,555),(815,582),(620,660),(430,630),(280,682)],(91,127,128,255))
    # small moon-like paper sun
    d=ImageDraw.Draw(im); d.ellipse((780,230,910,360),fill=(224,207,163,255)); d.ellipse((812,255,895,338),fill=(202,171,122,180))
    d.line(ribbon+[ribbon[0]],fill=(101,73,59,170),width=3,joint='curve')
    im.convert('RGB').save(os.path.join(OUT,'surreal-collage-desert.png'))

if __name__=='__main__':
    sample_coast(); sample_mountain(); sample_desert()
