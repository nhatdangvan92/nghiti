from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess,hashlib
pages=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./seo-data.cjs").pages))']))
Path('og').mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'; bold='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
colors={'office':('#14251f','#8ea791'),'cafe':('#30251d','#d3b78b'),'street':('#22312b','#d3c6a1'),'rain':('#1b2731','#a8bdca'),'quiet':('#232824','#a8b7a5')}
for p in pages:
 bg,accent=colors[p['room']]; im=Image.new('RGB',(1200,630),bg);d=ImageDraw.Draw(im);d.rounded_rectangle((45,45,1155,585),radius=35,outline=accent,width=2)
 d.text((80,76),'nghỉ tí.',font=ImageFont.truetype(bold,46),fill='#e9e3d5');d.text((80,144),'BLOG GIẢI LAO' if p['blog'] else 'KHÁM PHÁ NGHỈ TÍ',font=ImageFont.truetype(font,24),fill=accent)
 f=ImageFont.truetype(bold,55);lines=[];line=''
 for w in p['title'].split():
  n=(line+' '+w).strip()
  if d.textlength(n,font=f)>1010 and line:lines.append(line);line=w
  else:line=n
 if line:lines.append(line)
 y=207
 for line in lines:d.text((80,y),line,font=f,fill='#f3e7d3');y+=75
 d.line((80,489,1120,489),fill=accent,width=2);d.text((80,514),'Cuộc đời còn dài, nghỉ tí có sao!',font=ImageFont.truetype(font,27),fill=accent);d.text((80,552),'nghiti.onrender.com',font=ImageFont.truetype(font,22),fill='#dce7df')
 im.save('og/'+p['slug']+'.png',optimize=True)
