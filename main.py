import requests
from rich import print

# Точный адрес нашего старого модема
BASE_URL = "http://192.168.1.1"

def audit_modem():
    try:
        print("[cyan][*] Запрашиваем страницу модема...[/cyan]")
        response = requests.get(f"{BASE_URL}/html/nocard.html", timeout=5)
        
        if response.status_code == 200:
            print("[green][+] Успешный ответ от веб-интерфейса![/green]")
            print(f"[yellow][*] Размер ответа:[/yellow] {len(response.text)} байт")
            
            # Ищем заголовок страницы с помощью простого поиска по тексту (без BeautifulSoup)
            html_text = response.text
            if "<title>" in html_text and "</title>" in html_text:
                start = html_text.find("<title>") + 7
                end = html_text.find("</title>")
                title = html_text[start:end].strip()
                print(f"[cyan][*] Заголовок страницы (Title):[/cyan] {title}")
            else:
                print("[yellow][!] Тег title не найден в ответе.[/yellow]")
                
        else:
            print(f"[yellow][!] Модем ответил с кодом: {response.status_code}[/yellow]")
            
    except Exception as e:
        print(f"[red][!] Ошибка подключения: {e}[/red]")

if __name__ == "__main__":
    audit_modem()