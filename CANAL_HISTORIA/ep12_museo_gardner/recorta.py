"""Reencuadra las imágenes donde se colaron personajes (coordenadas sobre una hoja de 300 px de ancho). img/<id>.png -> img/rec/<id>.png (1080x1920)"""
import cv2, os
C = {3:(70,48),12:(40,198,175),16:(75,28,152),27:(72,163,146),15:(42,92),24:(15,200,188),14:(10,126,230),13:(0,8,232),4:(82,100,218),23:(97,150,200),25:(60,45,163),
     17:(50,213,180),20:(75,13,162),31:(0,130,150),10:(110,0,186),40:(25,65,155),42:(181,28,118),6:(0,0,150)}
C[3] = (70,48,162); C[12] = (82,133,152); C[17] = (45,226,170); C[15] = (42,92,248); os.makedirs("img/rec", exist_ok=True)
for i, (x, y, w) in C.items():
    I = cv2.imread(f"img/{i}.png"); k = I.shape[1]/300; h = w*16/9; h = min(h, I.shape[0]/k-y)
    if i == 42:   # cabeza cortada en la esquina
        M = I[:,:,0]*0; M[int(225*k):int((y+h)*k)+2, int(150*k):int(200*k)] = 255; I = cv2.inpaint(I, M, 5, cv2.INPAINT_TELEA)
    J = I[int(y*k):int((y+h)*k), int(x*k):int((x+w)*k)]; cv2.imwrite(f"img/rec/{i}.png", cv2.resize(J, (1080, 1920), interpolation=cv2.INTER_LANCZOS4))
print(I.shape)
