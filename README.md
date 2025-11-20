# PTT 八卦版熱門話題分析

## 專案簡介
這個專案透過網路爬蟲技術，抓取 PTT 八卦版的文章標題，進行中文斷詞與詞頻分析，並以文字雲和長條圖視覺化熱門話題。

## 技術棧
- **爬蟲**: `requests`, `BeautifulSoup`
- **數據處理**: `pandas`
- **中文文本處理**: `jieba`
- **視覺化**: `wordcloud`, `matplotlib`

## 安裝與執行
1. 安裝所需套件：
    ```bash
    pip install requests beautifulsoup4 jieba wordcloud matplotlib pandas
    ```
2. 首先執行爬蟲程式抓取資料：
    ```bash
    python ptt_crawler.py
    ```
3. 接著執行分析程式生成圖表：
    ```bash
    python analysis.py
    ```

## 成果展示
### 文字雲
![文字雲](wordcloud.png)
### 熱門關鍵字長條圖
![長條圖](bar_chart.png)

## 分析結論
從圖表中可以看出，在分析的期間內，PTT 八卦版最常討論的關鍵字是 `[這裡寫上你的觀察，例如：'網友', '台灣', '新聞'...]`，反映了當時的熱門話題趨勢。

## 未來展望
- 增加情感分析，判斷輿論風向。
- 抓取文章內文進行更深入的分析。
- 建立自動化腳本，定期追蹤話題變化。
