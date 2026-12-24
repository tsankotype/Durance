"""Build the two production variable TTFs from the editable Glyphs source."""
from pathlib import Path
import subprocess,sys,tempfile
from fontTools.ttLib import TTFont,newTable
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib.tables._f_v_a_r import NamedInstance
root=Path(__file__).resolve().parent.parent
weights=[(400,'Regular'),(500,'Medium'),(600,'SemiBold'),(700,'Bold'),(800,'ExtraBold'),(900,'Black')]
weight_values=[dict(value=w,name=n,flags=2 if w==400 else 0,**({'linkedValue':700} if w==400 else {})) for w,n in weights]
italic_values=[dict(value=0,name='Roman',flags=2,linkedValue=1),dict(value=1,name='Italic')]
with tempfile.TemporaryDirectory() as temp:
 combined=Path(temp)/'Durance-combined.ttf'
 subprocess.run([sys.executable,'-m','fontmake','-g',str(root/'sources/Durance.glyphs'),'-o','variable','--flatten-components','--filter','DecomposeTransformedComponentsIFilter(pre=True)','--filter','...','--output-path',str(combined)],check=True,cwd=temp)
 for kind,ital in [('Durance',0),('Durance-Italic',1)]:
  f=TTFont(combined)
  buildStatTable(f,[dict(tag='wght',name='Weight',ordering=0,values=weight_values),dict(tag='ital',name='Italic',ordering=1,values=italic_values)],elidedFallbackName='Regular')
  f=instantiateVariableFont(f,{'ital':ital},inplace=False,updateFontNames=True)
  buildStatTable(f,[dict(tag='wght',name='Weight',ordering=0,values=weight_values),dict(tag='ital',name='Italic',ordering=1,values=[italic_values[ital]])],elidedFallbackName='Regular')
  f['OS/2'].fsType=0
  f['OS/2'].fsSelection|=1<<7
  f['OS/2'].fsSelection|=1<<8
  f['OS/2'].sTypoAscender=f['hhea'].ascent=1000
  f['OS/2'].sTypoDescender=f['hhea'].descent=-200
  f['OS/2'].sTypoLineGap=f['hhea'].lineGap=0
  f['post'].italicAngle=-11.0 if ital else 0.0
  f['post'].underlineThickness=max(1,f['post'].underlineThickness)
  gasp=newTable('gasp');gasp.version=1;gasp.gaspRange={65535:10};f['gasp']=gasp
  # The design-space endpoints are unchanged: named intermediate weights are actual interpolations.
  f['fvar'].instances=[]
  for w,n in weights:
   style=('Italic' if n=='Regular' else n+' Italic') if ital else n
   ps='Durance-'+style.replace(' ','')
   i=NamedInstance(); i.coordinates={'wght':w}; i.flags=0
   i.subfamilyNameID=2 if w==400 else f['name'].addName(style)
   i.postscriptNameID=6 if w==400 else f['name'].addName(ps)
   f['fvar'].instances.append(i)
  f['name'].setName('Durance-'+('Italic' if ital else 'Regular'),6,3,1,0x409)
  # Remove stale double spaces from name entries, preserving their contents.
  for rec in f['name'].names:
   try:
    s=rec.toUnicode(); v=' '.join(s.split())
    if s!=v:rec.string=v.encode(rec.getEncoding())
   except (UnicodeError, LookupError):pass
  output=root/'fonts/variable'/f'{kind}[wght].ttf'; output.parent.mkdir(parents=True,exist_ok=True);f.save(output)
  print('Built',output,len(f.getBestCmap()),flush=True)
