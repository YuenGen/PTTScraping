import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

# 1. 設定基本變數
base_url = "https://www.ptt.cc"
gossiping_url = base_url + "/bbs/Gossiping/index.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# 2. 建立一個 Session 來維持 Cookie
session = requests.Session()
session.headers.update(headers)

# 3. 處理 18 歲確認頁面 (Over18)
# 首先訪問一次八卦版首頁，並發送 POST 請求通過年齡驗證
print("正在通過年齡驗證...")
over18_url = base_url + "/bbs/Gossiping/index.html"
over18_data = {"from": "/bbs/Gossiping/index.html", "yes": "yes"}
session.post(over18_url, data=over18_data)


# 4. 定義抓取單一頁面的函式
def get_page_articles(url, session):
    """抓取單一頁面的所有文章標題"""
    print(f"正在抓取: {url}")
    time.sleep(3)  # 重要！每次請求間隔 3 秒，做個有禮貌的爬蟲

    response = session.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    # 找到文章列表的區塊
    for entry in soup.find_all("div", class_="r-ent"):
        title_tag = entry.find("div", class_="title").a
        # 如果文章未被刪除，就有標題連結
        if title_tag:
            title = title_tag.text.strip()
            articles.append(title)
    return articles


# 5. 開始抓取多個頁面
all_articles = []
page_count = 20  # 設定要抓取的頁數，初學者可先設 3-5 頁測試

current_url = gossiping_url
for i in range(page_count):
    articles = get_page_articles(current_url, session)
    all_articles.extend(articles)

    # 找到「上一頁」的連結，準備抓取下一頁
    soup = BeautifulSoup(session.get(current_url).text, "html.parser")
    prev_link = soup.find("div", class_="btn-group-paging").find_all("a")[1]["href"]
    current_url = base_url + prev_link

# 6. 將結果存成 DataFrame 並輸出為 CSV 檔案
df = pd.DataFrame(all_articles, columns=["Title"])
df.to_csv("ptt_gossiping_titles.csv", index=False, encoding="utf-8-sig")
print(f"總共抓取了 {len(all_articles)} 篇文章標題，已儲存至 ptt_gossiping_titles.csv")
