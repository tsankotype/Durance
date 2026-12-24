"""Check essential Unicode coverage and the variable family configuration."""
from pathlib import Path
import glyphsets
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parent.parent
req=set(glyphsets.unicodes_per_glyphset('GF_Latin_Core'))
ua=set(map(ord,'АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯабвгґдеєжзиіїйклмнопрстуфхцчшщьюя'))
for path in sorted((root/'fonts/variable').glob('*.ttf')):
 f=TTFont(path);cmap=set(f.getBestCmap()); axes=[(a.axisTag,a.minValue,a.defaultValue,a.maxValue) for a in f['fvar'].axes]
 assert req <= cmap,req-cmap
 assert ua <= cmap,ua-cmap
 assert axes==[('wght',400.0,400.0,900.0)],axes
 assert f['OS/2'].fsType==0
 assert 'GSUB' in f and 'GPOS' in f
 print(path.name,f'{len(cmap)} codepoints, GF Latin Core {len(req)}/{len(req)}, Ukrainian alphabet {len(ua)}/{len(ua)}, {len(f["fvar"].instances)} named instances, fsType=0')
