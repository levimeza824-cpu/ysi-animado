"""citas de la Biblia (arriba a la derecha) para el armado final -> citas.ass"""
import escenas as X
h=lambda t:"%d:%02d:%05.2f"%(t//3600,t//60%60,t%60)
o="""[Script Info]
PlayResX: 1280
PlayResY: 720
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,BorderStyle,Encoding
Style: C,Cinzel,30,&H00B4DCF5,&H80101010,&H80000000,0,1.6,1,9,40,44,34,1,1
[Events]
Format: Layer,Start,End,Style,Text
"""
open("citas.ass","w").write(o+"".join(f"Dialogue: 0,{h(a)},{h(b)},C,{{\\fad(400,400)}}{t}\n" for a,b,t in X.citas()))
