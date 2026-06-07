"""OCR MCP Server — 基于 PaddleOCR 的文字识别 MCP 服务"""

import os
import logging
from fastmcp import FastMCP
from paddleocr import PaddleOCR

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("ocr-mcp")

# 支持的图片格式
SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".webp"}

# PaddleOCR 引擎（懒加载，首次调用时初始化）
_ocr_engine: PaddleOCR | None = None


def get_ocr_engine() -> PaddleOCR:
    """获取 PaddleOCR 引擎实例（单例模式）。"""
    global _ocr_engine
    if _ocr_engine is None:
        logger.info("正在初始化 PaddleOCR 引擎...")
        _ocr_engine = PaddleOCR(use_textline_orientation=True, lang="ch")
        logger.info("PaddleOCR 引擎初始化完成")
    return _ocr_engine


# 创建 MCP 服务
mcp = FastMCP("OCR Service 📝")


@mcp.tool
def ocr_image(image_path: str) -> str:
    """识别图片中的文字内容。

    使用 PaddleOCR 对指定图片进行光学字符识别（OCR），
    支持中文和英文，返回识别到的纯文本内容。

    Args:
        image_path: 图片文件的绝对路径

    Returns:
        识别到的文字内容（按行拼接），或错误信息
    """
    # 校验文件路径
    if not os.path.isabs(image_path):
        return f"错误：请提供绝对路径，当前路径为相对路径: {image_path}"

    if not os.path.exists(image_path):
        return f"错误：文件不存在: {image_path}"

    # 校验文件扩展名
    _, ext = os.path.splitext(image_path)
    if ext.lower() not in SUPPORTED_EXTENSIONS:
        return f"错误：不支持的图片格式: {ext}，支持的格式: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"

    # 校验文件可读
    if not os.access(image_path, os.R_OK):
        return f"错误：文件无法读取（权限不足）: {image_path}"

    logger.info(f"开始 OCR 识别: {image_path}")

    try:
        ocr = get_ocr_engine()
        result = ocr.predict(image_path)
    except Exception as e:
        error_msg = f"错误：OCR 识别失败: {e}"
        logger.error(error_msg)
        return error_msg

    # 解析 PaddleOCR 3.x 结果
    # result 是一个生成器，每个元素是 OCRResult 对象
    # rec_texts 字段包含识别的文字列表
    all_texts = []
    for page in result:
        texts = page.get("rec_texts", [])
        all_texts.extend(texts)

    if not all_texts:
        return "（图片中未识别到文字内容）"

    text_content = "\n".join(all_texts)
    logger.info(f"OCR 识别完成，共 {len(all_texts)} 行")
    return text_content


if __name__ == "__main__":
    logger.info("启动 OCR MCP 服务（SSE 模式，端口 8765）...")
    mcp.run(transport="sse", host="0.0.0.0", port=8765)
