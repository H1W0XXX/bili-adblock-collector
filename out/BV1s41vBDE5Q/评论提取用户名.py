import pandas as pd
import re

# 读取 CSV
df = pd.read_csv("./BV1s41vBDE5Q.csv")

# 拼接所有评论文本
all_text = " ".join(df["content"].astype(str))

# 正则：@开头，仅小写字母数字-，至少1字母+1数字，长度≥5
pattern = re.compile(r'@(?=[a-z0-9-]{5,})(?=[a-z0-9-]*[a-z])(?=[a-z0-9-]*\d)[a-z0-9-]+')

# 查找所有匹配
matches = pattern.findall(all_text)

# 去重且保持顺序
seen = set()
unique = []
for m in matches:
    if m not in seen:
        seen.add(m)
        unique.append(m)

# 保存结果
out_path = "./unique_usernames.txt"
with open(out_path, "w", encoding="utf-8") as f:
    for name in unique:
        f.write(name + "\n")

print(f"共提取 {len(unique)} 个唯一用户名，结果已保存到 {out_path}")
