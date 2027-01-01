# muse-price-watch — 价格盯守（Muse 技能）

> 🧰 免费在线工具箱：**[www.tvpps.com](https://www.tvpps.com)** —— 常用在线工具集合，打开即用。

给 Muse（或任何能跑 Python 的 AI Agent）用的极简工具，借鉴社区技能概念、自己重写，安全只读、无需账号密钥。

盯商品/套餐页面价格，记录历史，check 时报告变没变；自动识别带货币符号的价格，也可自定义正则精准抓。

## 安装（Muse）

```bash
git clone https://github.com/tvppscom/muse-price-watch.git ~/workspace/custom-skills/price-watch
```

## 直接使用

```bash
python3 scripts/pricewatch.py add <名字> <网址> [正则] / check / list / remove <名字>
```

## 许可

MIT

---

🧰 更多免费在线工具：**[www.tvpps.com](https://www.tvpps.com)**

## 作者的其它项目

- 🖥️ 便宜 VPS 优惠文章：[blog.tvpps.com](https://blog.tvpps.com)（美国 VPS 分类）
- 💰 RackNerd 便宜 KVM VPS（年付 $21.99 起，续费同价）：[点击购买](https://my.racknerd.com/aff.php?aff=5534&pid=952)
  —— 这是作者的推广（AFF）链接：通过它购买，作者可能获得佣金，你的购买价格不变。不想用推广链接，可自行搜索 RackNerd 官网购买。

仓库地址：https://github.com/tvppscom/muse-price-watch

## Muse 邀请码（新用户 48 小时内）

刚注册 Muse 的朋友注意：邀请码要在注册后 48 小时内兑换，入口是 Muse App「设置 > Redeem referral code」，或网页版「Settings > General > Usage > Redeem invite code」。

作者的邀请码：**`5UKIIR`**。披露：这是作者本人的邀请码，按 Muse 邀请页当前条款，兑换成功时双方都有词元奖励；奖励数和剩余名额以邀请页显示为准，填不了说明名额已用完或已过 48 小时。

New to Muse? Redeem an invite code within 48 hours of joining (App: Settings > Redeem referral code). My code: **`5UKIIR`** — disclosure: this is my own code, and under Muse's current invite terms both sides get bonus tokens when redemption succeeds.

## 2026-12-31 更新

- 保留币种与月付/年付、中文编码、明确状态路径和原子保存。
- 新增离线自检：`python3 tests/test_offline.py`（不联网）。
