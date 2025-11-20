import pandas as pd
import jieba
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import platform
import os


# 設定中文字型
def set_chinese_font():
    """根據作業系統設定中文字型"""
    system = platform.system()

    if system == "Darwin":  # macOS
        # 嘗試多個 macOS 內建中文字型
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
            "/System/Library/Fonts/STHeiti Light.ttc",
            "/Library/Fonts/Microsoft/JhengHei.ttf",
        ]

        for font_path in font_paths:
            if os.path.exists(font_path):
                plt.rcParams["font.sans-serif"] = [
                    "PingFang",
                    "Heiti TC",
                    "Microsoft JhengHei",
                ]
                return font_path

        # 如果都找不到，使用 matplotlib 的預設中文字型
        plt.rcParams["font.sans-serif"] = ["Arial Unicode MS", "Heiti TC"]
        return None

    elif system == "Windows":
        plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei", "SimHei"]
        return "C:/Windows/Fonts/msjh.ttc"

    else:  # Linux
        plt.rcParams["font.sans-serif"] = ["WenQuanYi Micro Hei", "Noto Sans CJK TC"]
        return "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"


# 設定字型
chinese_font_path = set_chinese_font()
plt.rcParams["axes.unicode_minus"] = False

# 1. 讀取數據
try:
    df = pd.read_csv("ptt_gossiping_titles.csv")
    titles = df["Title"].tolist()
    print(f"總共有 {len(titles)} 篇文章標題可供分析")
except FileNotFoundError:
    print("錯誤：找不到 ptt_gossiping_titles.csv 檔案，請先執行爬蟲程式")
    exit()

# 2. 中文斷詞
print("正在進行中文斷詞...")
all_terms = []

for title in titles:
    terms = jieba.cut(title, cut_all=False)
    filtered_terms = [term for term in terms if len(term) > 1 and term.strip()]
    all_terms.extend(filtered_terms)

# 3. 計算詞頻
print("正在計算詞頻...")
term_freq = Counter(all_terms)
top_20_terms = term_freq.most_common(20)
print("前 20 個熱門關鍵字：")
for term, freq in top_20_terms:
    print(f"{term}: {freq}")

# 4. 生成文字雲
print("正在生成文字雲...")
word_freq_dict = dict(term_freq)

try:
    # 如果找到了字型路徑就使用，否則讓 wordcloud 使用預設字型
    if chinese_font_path:
        wordcloud = WordCloud(
            font_path=chinese_font_path,
            width=800,
            height=600,
            background_color="white",
            max_words=100,
        ).generate_from_frequencies(word_freq_dict)
    else:
        wordcloud = WordCloud(
            width=800, height=600, background_color="white", max_words=100
        ).generate_from_frequencies(word_freq_dict)

    # 顯示並儲存文字雲
    plt.figure(figsize=(10, 8))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("PTT 八卦版熱門話題文字雲", fontsize=16)
    plt.tight_layout()
    plt.savefig("wordcloud.png", dpi=300, bbox_inches="tight")
    plt.show()
    print("文字雲生成成功！")

except Exception as e:
    print(f"生成文字雲時出錯: {e}")
    print("跳過文字雲生成，繼續執行長條圖...")

# 5. 繪製長條圖
try:
    terms, counts = zip(*top_20_terms[:10])

    plt.figure(figsize=(12, 6))
    plt.bar(terms, counts, color="skyblue")
    plt.title("PTT 八卦版熱門關鍵字 Top 10")
    plt.xlabel("關鍵字")
    plt.ylabel("出現次數")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
    plt.show()
    print("長條圖生成成功！")

except Exception as e:
    print(f"生成長條圖時出錯: {e}")

print("分析完成！")
