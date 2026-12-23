<!-- mcp-name: io.github.tanbopiao/tiangang-hu -->
# 天罡壶 · 淬炼熔炉 · tiangang-hu

> 铭文：天罡炼物，粗进精出

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**tiangang-hu** is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. 粗料入壶，N 轮淬炼按规去杂，精料出壶，淬炼留痕可溯。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install tiangang-hu
```

### Run as MCP server (stdio)

```bash
tiangang-hu-mcp
```

### Use as a library

```python
from tiangang_hu.core import load, refine, pour
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `load` | raw material | crucible state |
| `refine` | rule | one pass, provenance kept |
| `pour` | — | refined output with history |

## 逻辑本体

粗料入壶，经 N 轮淬炼（每轮按规去杂），精料出壶；淬炼留痕可溯。

## 架构

```
熔炉（三段流水）
  ├─ 投料 load：粗料入壶
  ├─ 淬炼 refine：按规去杂，留痕
  └─ 出料 pour：精料出壶，附淬炼史
```

## 算子注册

- `load`
- `refine`
- `pour`

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## FAQ

**What is tiangang-hu?**
天罡壶 · 淬炼熔炉 · tiangang-hu (tiangang-hu) — bash pip install tiangang-hu. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

## Agent 一键接入

```bash
pip install tiangang-hu
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
