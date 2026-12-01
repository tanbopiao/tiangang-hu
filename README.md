<!-- mcp-name: io.github.tanbopiao/tiangang-hu -->
# 天罡壶 · 淬炼熔炉 · tiangang-hu

> 铭文：天罡炼物，粗进精出

## English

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
