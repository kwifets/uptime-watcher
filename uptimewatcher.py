import requests

def check_site(url):
    if not url.startswith('http'):
        url = 'http://' + url
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, timeout=10, allow_redirects=True, headers=headers)
        if response.status_code < 400:
            # response.elapsed — время от отправки запроса до получения ответа
            elapsed = response.elapsed.total_seconds()
            return True, elapsed
        else:
            return False, None
    except requests.exceptions.RequestException:
        return False, None

# Тестируем
urls = [
    "https://www.google.com",
    "https://pypi.org",
    "https://github.com",
    "https://this-site-does-not-exist-123.com"
]

for site in urls:
    is_up, elapsed = check_site(site)
    if is_up:
        print(f"[OK]   {site} — работает (ответ за {elapsed:.3f} сек)")
    else:
        print(f"[FAIL] {site} — недоступен")