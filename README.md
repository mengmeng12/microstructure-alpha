# P2 · 订单流与交易成本

同一笔订单的信息，在信号可见和交易执行之间还能保留多少？

**2026-12-29 · 合成事件**　在假设做市商 30 毫秒后改价的路径中，执行延迟从 0 增到 40 毫秒，零附加费收益从约 +3 降至 −2 bp。

[首轮结果与复现命令](RESULTS.md) · [跨组审查](https://github.com/mengmeng12/alpha-research-inputs/blob/main/REVIEW.md)

[研究计划](PLAN.md) · [输入契约](https://github.com/mengmeng12/alpha-research-inputs/blob/main/CONTRACT.md) · [研究协议](https://github.com/mengmeng12/alpha-research-inputs/blob/main/PROTOCOL.md) · [六组进度](https://github.com/mengmeng12/alpha-research-inputs)


## 本地复核

本轮使用 Python 3.13.5 和标准库。无需真实订单与报价。

```sh
python -B -m unittest discover -v
```
