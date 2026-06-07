# OCR MCP Server Design

## Overview

A lightweight MCP (Model Context Protocol) server that provides OCR (Optical Character Recognition) capabilities via PaddleOCR, exposed as an MCP tool over SSE transport.

## Requirements

- **Language**: Chinese + English recognition
- **Input**: Image file path (absolute path on the server machine)
- **Output**: Plain text string (all recognized text lines joined)
- **Transport**: SSE (HTTP)
- **Scope**: General-purpose OCR, single image at a time

## Architecture

**Single-file architecture** — `server.py` contains the MCP server setup, OCR engine initialization, and tool definition. No module splitting needed at this scale.

### Project Structure

```
one_mcp/
├── server.py          # MCP service entry + OCR tool definition
├── requirements.txt   # Python dependencies
├── README.md          # Usage instructions
└── .gitignore
```

## Tech Stack

| Component     | Choice          | Rationale                                |
|---------------|-----------------|------------------------------------------|
| MCP Framework | FastMCP 2.x     | Modern Python MCP framework with SSE     |
| OCR Engine    | PaddleOCR       | Excellent Chinese recognition, open source|
| DL Framework  | PaddlePaddle    | Required by PaddleOCR                    |
| Transport     | SSE (HTTP)      | Supports remote clients, multi-client    |

## MCP Tool: `ocr_image`

### Input Parameters

| Parameter    | Type   | Required | Description                    |
|-------------|--------|----------|--------------------------------|
| `image_path`| string | Yes      | Absolute path to the image file|

### Output

- **Success**: Plain text string with all recognized text lines joined by newline characters
- **Error**: Descriptive error message string (file not found, unsupported format, OCR failure, etc.)

### Behavior

1. Validate `image_path` — check file exists and has a supported image extension (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.tiff`, `.webp`)
2. Run PaddleOCR on the image with `lang='ch'` for Chinese + English recognition
3. Extract text from all detected regions, preserving line order
4. Return joined plain text

### Error Handling

| Error Case              | Response                                    |
|-------------------------|---------------------------------------------|
| File does not exist     | `"Error: File not found: <path>"`           |
| Unsupported format      | `"Error: Unsupported image format: <ext>"`  |
| OCR engine failure      | `"Error: OCR failed: <detail>"`             |

## Service Configuration

- **Host**: `0.0.0.0` (accessible from any network interface)
- **Port**: `8765`
- **PaddleOCR initialization**: Lazy-loaded on first request, then cached for subsequent requests. Uses `use_angle_cls=True` and `lang='ch'`.

## Dependencies

```
fastmcp>=2.0
paddleocr>=2.7
paddlepaddle>=2.5
```

## Startup

```bash
pip install -r requirements.txt
python server.py
```

The server starts in SSE mode on `http://0.0.0.0:8765/sse`.

## Future Considerations (Out of Scope)

These are explicitly NOT part of the current implementation:

- Batch OCR processing
- URL-based image input
- Structured output with bounding boxes and confidence scores
- Multi-language configuration
- Authentication or rate limiting
