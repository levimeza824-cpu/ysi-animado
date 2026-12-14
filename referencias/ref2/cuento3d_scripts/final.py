"""cuento-3d: une imagen + color de la ficha + subtítulos + mezcla. Exporta 1080x1920, 30 fps, H.264, AAC 48 kHz.
Uso: final.py imagen.mp4 subtitulos.ass mezcla.wav salida.mp4 [grade=1]"""
import sys, subprocess, os
vid, ass, mix, dst = sys.argv[1:5]
GRADE = len(sys.argv) <= 5 or sys.argv[5] != "0"
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
g = "eq=contrast=0.64:saturation=0.80:brightness=0.0,colorbalance=rs=0.05:bs=-0.03:rh=0.04:bh=-0.04," if GRADE else ""
vf = f"scale=1080:1920:flags=lanczos,{g}ass={ass}:fontsdir={FONTS},fps=30,format=yuv420p"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", mix, "-map", "0:v", "-map", "1:a", "-vf", vf,
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                "-movflags", "+faststart", dst], check=True)
print("listo", dst)
