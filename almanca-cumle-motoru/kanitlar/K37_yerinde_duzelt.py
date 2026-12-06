# -*- coding: utf-8 -*-
"""K37 ALL PDF yerinde düzeltme. Python + PyMuPDF + Pillow gerektirir.
Orijinal hash eşleşmeden işlem yapmaz; özgün PDF korunur.
K37 kısmi adaydır; iki format kabulü veya sadeleşmiş kitap değildir."""
import fitz, shutil, hashlib, sys
from PIL import Image, ImageChops, ImageDraw
from pathlib import Path
src=Path(sys.argv[1]); out=Path(sys.argv[2])
assert src.resolve()!=out.resolve() and not out.exists()
assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()=='da87e25d31a5876baaba6b20319811362470430a6f19071a6d24c89fc112e309'
font=sys.argv[3] if len(sys.argv)>3 else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
patches={
777:('A1-MARKT-37',['kein Käse: peynir yok; ein Brot: bir ekmek.','Ich habe ein Brot für dich. de uygun cevaptır.']),
802:('A1-HEALTH-37',['Mir geht es besser: daha iyiyim. mir = Dativ.','Mir geht es gut, danke. da uygun cevaptır.']),
808:('A1-POST-37',['Şehir: nach Berlin; ülke: in die Türkei.','es = das Paket. Nein ile hedefi reddederiz.']),
827:('A1-BANK-37',['Hast du ...? sorusuna Ja ile cevap verilir.','Ja, ich habe jetzt ein Konto. da uygundur.']),
855:('A1-FREUND-37',['Wo bist du? konumu sorar; bitte rica bildirir.','Ich bin fast am Eingang. da uygun bir cevaptır.'])}
shutil.copyfile(src,out)
s=fitz.open(src); d=fitz.open(out); f=fitz.Font(fontfile=font)
assert len(s)==3555
for pg,(qid,lines) in patches.items():
 p=d[pg-1]; spans=[z for b in p.get_text('dict')['blocks'] if b.get('type')==0 for l in b['lines'] for z in l['spans']]
 first=[(i,z) for i,z in enumerate(spans) if z['text'].startswith('Yan hikâyeden bir örnek.') and z['bbox'][0]<50 and 260<z['bbox'][1]<320]; assert len(first)==1
 i,z=first[0]; z2=spans[i+1]; assert z2['text'].strip()=='edilebilir.' and z2['bbox'][0]<50
 assert any(qid in z['text'] for z in spans)
 rect=fitz.Rect(z['bbox'])|fitz.Rect(z2['bbox']); rect=fitz.Rect(rect.x0-.3,rect.y0-.3,rect.x1+.3,rect.y1+.3)
 old=s[pg-1]; assert not list(p.annots() or [])
 p.add_redact_annot(rect,fill=False,cross_out=False);p.apply_redactions(images=0,graphics=0,text=0)
 p.insert_font(fontname='K37DVS',fontfile=font); color=tuple(((z['color']>>x)&255)/255 for x in (16,8,0)); size=z['size']
 for line,z0 in zip(lines,[z,z2]):
  assert f.text_length(line,fontsize=size)<=247
  p.insert_text(z0['origin'],line,fontsize=size,fontname='K37DVS',color=color,overlay=True)
 mat=fitz.Matrix(2,2); a=old.get_pixmap(matrix=mat,alpha=False); b=p.get_pixmap(matrix=mat,alpha=False)
 diff=ImageChops.difference(Image.frombytes('RGB',(a.width,a.height),a.samples),Image.frombytes('RGB',(b.width,b.height),b.samples))
 mask=fitz.Rect(40,rect.y0-2,293,rect.y1+2)
 ImageDraw.Draw(diff).rectangle([int(mask.x0*2),int(mask.y0*2),int(mask.x1*2+1),int(mask.y1*2+1)],fill=(0,0,0)); assert diff.getbbox() is None
 assert all(line in p.get_text() for line in lines); assert p.get_links()==old.get_links()
d.saveIncr();d.close();s.close()
with src.open('rb') as a,out.open('rb') as b:
 while True:
  chunk=a.read(1024*1024)
  if not chunk:break
  assert b.read(len(chunk))==chunk
s=fitz.open(src);d=fitz.open(out);assert len(d)==len(s)==3555;assert d.get_toc()==s.get_toc()
for pg,(_,lines) in patches.items():assert all(line in d[pg-1].get_text() for line in lines)
for i in range(len(s)):
 if i+1 in patches:continue
 a,b=s[i],d[i];assert a.xref==b.xref and s.xref_object(a.xref)==d.xref_object(b.xref);assert a.get_contents()==b.get_contents();assert all(s.xref_stream_raw(z)==d.xref_stream_raw(z) for z in a.get_contents())
print('5/5 PASS; 3555 sayfa; 3550 sayfa değişmedi; SHA256:',hashlib.file_digest(out.open('rb'),'sha256').hexdigest())
