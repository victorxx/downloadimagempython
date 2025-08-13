from playwright.sync_api import sync_playwright
import time
import requests
import os

caminho_destino = r'C:\Users\vitor\Desktop\\'
if not os.path.exists(caminho_destino):
    os.makedirs(caminho_destino)

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Deixe visível se quiser ver o processo
        page = browser.new_page()
        page.goto('https://br.pinterest.com/uniter1265/garotas-japonesas/', timeout=5000000)
        page.wait_for_load_state('networkidle')

        for x in range(5):
            page.mouse.wheel(0, 1000000)
            time.sleep(1)
            imagens = page.locator('img')
            contagem = imagens.count()
            print(f'Total de imagens encontradas até o momento: {contagem}')

        for y in range(contagem):
            try:
                src = imagens.nth(y).get_attribute('src')
                if src and src.startswith('http'):
                    nome_arquivo = f'imagem_{y}.jpg'
                    caminho_arquivo = os.path.join(caminho_destino, nome_arquivo)
                    resposta = requests.get(src, timeout=10)
                    if resposta.status_code == 200:
                        with open(caminho_arquivo, 'wb') as file:
                            file.write(resposta.content)
                        print(f'Imagem {y} baixada com sucesso.')
                    else:
                        print(f'Falha ao baixar imagem {y} - Status: {resposta.status_code}')
                else:
                    print(f'Src inválido na imagem {y}')
            except Exception as e:
                print(f'Erro ao baixar imagem {y}: {e}')

        browser.close()
        print('Programa finalizado com sucesso.')

except Exception as e:
    print(f'Ocorreu um erro: {e}')
