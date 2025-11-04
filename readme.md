# Bilibili 评论区广告号用户名id收集与屏蔽

> 目标：从指定视频收集**所有评论与子评论** → 提取**疑似广告号用户名** → 批量转换为**个人空间 URL** →使用chrome扩展**屏蔽这些广告号**。


---

## 1) 抓取评论与子评论（[blblcd](https://github.com/WShihan/blblcd）)

1. 准备 `cookie.txt`

   * 登录 B站 → 打开任意接口请求 → 复制 **完整 Cookie**（整串；以分号 `;` 分隔的 `key=value`），粘贴到 `cookie.txt`。
2. 执行命令（示例）：

   ```bash
   .\blblcd.exe video 视频BV号 --cookie cookie.txt --corder 2 --output .\out
   ```

   * `--corder 2`：按**回复顺序**抓取，能把楼中楼拉全。
   * 输出：`out\BVxxxx.csv`（含评论与子评论文本）。
   * 视频BV号随便找一个或者多个讨论屏蔽广告号的视频

> 常见问题：若只抓到少量评论，多为 Cookie 失效，重新复制更新即可。并发量可用 `--workers N` 调整。

---

## 2) 从 CSV 提取**广告号用户名**（Python 脚本）

* **输入**：`out/BVxxxx.csv`
* **输出**：`unique_usernames.txt`（每行一个 `@用户名`，去重）

**正则规则（说明）**

* 仅匹配以 `@` 开头；
* 只允许 **小写字母 a-z、数字 0-9、短横线 -**；
* **长度 ≥ 5**（不含 @）；
* **至少包含 1 个小写字母 + 1 个数字**。

> 该脚本会遍历 CSV 的 `content` 列，提取符合规则的用户名，并去重输出到 `unique_usernames.txt`。

**运行命令（示例）**：

```bash
python .\评论提取用户名.py
# 没写解析cli，需要自己手动改代码里面的csv路径
# 输出unique_usernames.txt，自己看一遍有没有提取错误的
```

---

## 3) 在浏览器里把用户名转换为个人空间 URL（JS 脚本）

* **接口说明**：在已登录 B站的浏览器环境，使用
  `https://api.bilibili.com/x/polymer/web-dynamic/v1/mention/search?keyword=@用户名`
  返回包含 `uid` 的用户对象；拼出
  `https://space.bilibili.com/{uid}`。

**使用步骤**

1. 打开任意 B站页面并确认处于登录态。
2. `F12` 打开开发者工具 → Console。
3. 将 `./用户名提取id_js.txt` 的内容粘贴到 Console 回车加载。
4. 按脚本提示把 `unique_usernames.txt` 的内容分批传入执行（或直接粘贴数组），运行后会在 Console 输出 **URL 列表**。
5. 复制 Console 输出，保存为 `urls.txt`。

> 说明：JS 脚本已按你的匹配方式处理：**仅当返回项的 `name` 与输入的 `@用户名`（`'@'+user.name`）精确匹配**时，才收录对应 `uid` 的空间链接。

---

## 4) 输出产物

* `unique_usernames.txt`：去重后的疑似广告号 `@用户名` 列表
* `urls.txt`：上述用户名对应的 `https://space.bilibili.com/{mid}` 列表（每行一个）

---

## 5) 批量拉黑（浏览器扩展）

* 使用 [Bilibili Block Extension](https://github.com/Nothing1024/bilibili-block-extension) 扩展来批量拉黑广告号：

  * **安装扩展**：下载并安装 [Bilibili Block Extension](https://github.com/Nothing1024/bilibili-block-extension)。
  * **导入 `urls.txt` 或 `unique_usernames.txt`**：通过扩展的设置页面，导入用户列表。
  * **屏蔽广告号**：在 B站评论区自动屏蔽列表中的广告号用户。

---



---

## 注意事项

* 合理使用数据，仅用于个人过滤与研究，遵循 B站用户协议。
* 接口可能在不同时间有风控/签名策略调整；若命中风控，放缓频率或改用已验证的接口路径。
* `cookie.txt` 为敏感信息，请妥善保管，不要上传或共享。

---

## 快速回顾（最少命令版）

1. 抓取评论到 CSV：

   ```bash
   .\blblcd.exe video 视频BV号 --cookie cookie.txt --corder 2 --output .\out
   ```
2. 提取用户名：

   ```bash
   python 评论提取用户名.py
   ```
3. 浏览器 Console 运行 `用户名提取id_js.txt`，得到 `urls.txt`(直接把浏览器控制台的输出复制给浏览器扩展解析即可屏蔽)。
4. 使用 [Bilibili Block Extension](https://github.com/Nothing1024/bilibili-block-extension) 导入名单并批量屏蔽广告号。
