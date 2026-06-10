import cv2
import numpy as np
import pytesseract
import easyocr
import os



reader = easyocr.Reader(["pt", "en"])

# Caminho do executável do Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\laris\Tesseract-OCR\tesseract.exe"

PASTA_IMAGENS = "placas_exercicio"
TOTAL_IMAGENS = 20


def main():
    """
    Função principal: percorre todas as imagens do dataset e processa cada uma
    """
   
    with open("resultado_easy_ocr.txt", "w", encoding="utf-8") as file_easy, \
         open("resultado_tesseract.txt", "w", encoding="utf-8") as file_tesseract:

        for i in range(1, TOTAL_IMAGENS + 1):
            placas_processadas = processar_imagem(i)

    
            if not placas_processadas:
                file_easy.write(f"Imagem {i}.JPG: Nenhuma placa detectada\n")
                file_tesseract.write(f"Imagem {i}.JPG: Nenhuma placa detectada\n")
                continue

            for j, placa in enumerate(placas_processadas):
                texto_easy = easy_ocr(placa)
                texto_tesseract = tesseract_ocr(placa)

                file_easy.write(f"Imagem {i}.JPG placa {j + 1}: {texto_easy}\n")
                file_tesseract.write(f"Imagem {i}.JPG placa {j + 1}: {texto_tesseract}\n")

    print("Processamento concluído. Resultados salvos em resultado_easy_ocr.txt e resultado_tesseract.txt")


def processar_imagem(numero_imagem):
    """
    Lê a imagem do dataset, detecta regiões de placa via Haar Cascade
    e aplica pré-processamento para melhorar a qualidade do OCR.

    """
    caminho = os.path.join(PASTA_IMAGENS, f"{numero_imagem}.JPG")

 
    if not os.path.exists(caminho):
        print(f"[AVISO] Arquivo não encontrado: {caminho}")
        return []

    imagem = cv2.imread(caminho)

    if imagem is None:
        print(f"[AVISO] Falha ao carregar imagem: {caminho}")
        return []

    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    # Detector Haar Cascade para placas no padrão russo/europeu.
  
    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_russian_plate_number.xml"
    )

    placas_detectadas = detector.detectMultiScale(cinza, 1.1, 5, minSize=(60, 20))

    placas_processadas = []

    for (x, y, w, h) in placas_detectadas:
        
        roi = cinza[y:y + h, x:x + w]

        # Amplia 3x para melhorar a resolução antes do OCR
        roi = cv2.resize(roi, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)

        # Filtro bilateral
        bilateral = cv2.bilateralFilter(roi, 9, 75, 75)

        #gaussiana
        adaptativo = cv2.adaptiveThreshold(
            bilateral,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            91,  
            9     
        )

        #blur
        blur = cv2.GaussianBlur(adaptativo, (3, 3), 0)

       
        kernel = np.ones((2, 2), np.uint8)
        resultado = cv2.erode(blur, kernel, iterations=1)
        resultado = cv2.dilate(resultado, kernel, iterations=1)

        placas_processadas.append(resultado)

    return placas_processadas


def easy_ocr(placa):
    """
    Extrai texto da imagem da placa usando EasyOCR.

    """
    resultado = reader.readtext(placa)

    if resultado:
       
        textos = [item[1] for item in resultado]
        texto_final = " ".join(textos).strip()
        return texto_final

    return "Placa nao encontrada"



def tesseract_ocr(placa):
    """
    Utiliza a biblioteca Tesseract para extrair o texto da imagem da placa.

    """
   
    config = "--psm 7 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    texto = pytesseract.image_to_string(placa, config=config)

    if texto.strip():
        return texto.strip()

    return "Placa nao encontrada"


if __name__ == "__main__":
    main()