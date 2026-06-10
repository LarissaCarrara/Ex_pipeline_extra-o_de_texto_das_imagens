# 🚗 Reconhecimento de Placas Veiculares com Tesseract OCR e EasyOCR
Integrantes: João Victor Cardoso e Larissa Motta Carrara

Engenharia da Computação - 9° semestre
## 📋 Descrição

Este projeto foi desenvolvido para a disciplina de **Processamento Digital de Imagens** com o objetivo de detectar placas veiculares em imagens e realizar o reconhecimento óptico de caracteres (OCR).

Foram implementadas duas abordagens de OCR:

- 🔹 Tesseract OCR
- 🔹 EasyOCR

A mesma etapa de pré-processamento foi aplicada para ambas as ferramentas, permitindo uma comparação justa dos resultados obtidos.

---

# 🎯 Objetivo

Desenvolver um pipeline capaz de:

- Detectar placas veiculares em imagens;
- Extrair a região da placa (ROI - Region of Interest);
- Aplicar técnicas de pré-processamento para melhorar a qualidade da imagem;
- Realizar OCR utilizando Tesseract OCR;
- Realizar OCR utilizando EasyOCR;
- Gerar arquivos `.txt` contendo os resultados reconhecidos por cada abordagem.

  # 📦 Instalação

## Instalar as bibliotecas Python

```bash
pip install opencv-python
pip install numpy
pip install pytesseract
pip install easyocr
```

## Instalar o Tesseract OCR

Baixe e instale o Tesseract OCR:

https://github.com/UB-Mannheim/tesseract/wiki

Após a instalação, ajuste o caminho do executável no código:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\laris\Tesseract-OCR\tesseract.exe"
```
