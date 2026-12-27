---
name: price-watch
description: 盯商品/套餐页面价格，记录历史，check 时报告变没变；自动识别带货币符号的价格，也可自定义正则精准抓。 Muse's own read-only/local script, no account or key. Use when the user needs this capability.
---

# price-watch — 价格盯守

由 tvppscom 发布（免费在线工具箱 www.tvpps.com）。借鉴社区技能概念、自己重写，安全只读。

```bash
python3 ~/workspace/custom-skills/price-watch/scripts/pricewatch.py add <名字> <网址> [正则] / check / list / remove <名字>
```

盯商品/套餐页面价格，记录历史，check 时报告变没变；自动识别带货币符号的价格，也可自定义正则精准抓。
