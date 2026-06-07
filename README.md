# OCR MCP Server

基于 [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) 的文字识别 MCP 服务，使用 [FastMCP](https://gofastmcp.com/) 构建。

## 功能

- 📝 图片文字识别（支持中文、英文）
- 🔌 MCP 协议，可集成到 Claude Desktop、Cursor 等 AI 客户端
- 🌐 SSE (HTTP) 传输，支持远程调用

## 安装

```bash
# 创建虚拟环境（推荐）
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# 安装依赖
pip install -r requirements.txt
```

## 启动服务

```bash
python server.py
```

服务将在 `http://0.0.0.0:8765/sse` 启动。

## MCP 客户端配置

### Claude Desktop

在 `claude_desktop_config.json` 中添加：

```json
{
  "mcpServers": {
    "ocr": {
      "url": "http://localhost:8765/sse"
    }
  }
}
```

### Cursor

在 `.cursor/mcp.json` 中添加：

```json
{
  "mcpServers": {
    "ocr": {
      "url": "http://localhost:8765/sse"
    }
  }
}
```

## 使用示例

MCP 客户端连接后，可调用 `ocr_image` 工具：

```
工具: ocr_image
参数: {"image_path": "/path/to/your/image.png"}
```

返回图片中识别到的所有文字内容。

## 支持的图片格式

PNG、JPG/JPEG、BMP、TIFF、WebP

## 技术栈

| 组件 | 说明 |
|------|------|
| FastMCP 2.x | MCP 协议框架 |
| PaddleOCR | OCR 引擎 |
| PaddlePaddle | 深度学习框架 |
