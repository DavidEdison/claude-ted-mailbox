from PIL import Image, ImageFilter, ImageEnhance
import glob
T='/tmp/claude-tool-results/*/'
g=lambda t: glob.glob(T+f'mcp-remote-devices-blob-*{t}*.jpg')[0]
s1=Image.open(g('quzn0z')).convert('RGB'); s2=Image.open(g('rxwynd')).convert('RGB')
boxes={'emerald_oval':(s1,(10,68,488,426)),'pink_bypass':(s1,(489,16,937,478)),'sapphire_band':(s1,(10,497,488,930)),'ruby_halo':(s1,(499,487,937,930)),
       'solitaire':(s2,(10,17,488,477)),'rose_square':(s2,(493,10,957,484)),'paraiba':(s2,(10,510,488,935)),'emerald_gold':(s2,(490,563,957,880))}
for n,(im,b) in boxes.items():
    c=im.crop(b); w,h=c.size; c=c.resize((w*2,h*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
    ImageEnhance.Contrast(c).enhance(1.04).save(f'raw/{n}.jpg',quality=92); print(n,c.size)
