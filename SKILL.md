---
name: price-watch
description: 盯商品或套餐页面价格，保留币种和月付/年付周期，记录历史并报告变化；状态文件明确指定、原子保存。
---

# price-watch — 价格盯守

由 tvppscom 发布（免费在线工具箱 www.tvpps.com）。Python 标准库、只读、无账号无密钥。

```bash
python3 ~/workspace/custom-skills/price-watch/scripts/pricewatch.py --state <状态文件.json> add <名字> <网址> [正则]
python3 ~/workspace/custom-skills/price-watch/scripts/pricewatch.py --state <状态文件.json> check
python3 ~/workspace/custom-skills/price-watch/scripts/pricewatch.py --state <状态文件.json> list
python3 ~/workspace/custom-skills/price-watch/scripts/pricewatch.py --state <状态文件.json> remove <名字>
```

自动识别带货币符号的价格，并尽量保留 USD/CNY/EUR/GBP 与月付/年付；也可自定义正则精准抓。状态默认存 `~/.local/state/price-watch/state.json`，不再散落在当前目录。页面价格只是抽查，购买前以官网下单页为准。
