import os
from dotenv import load_dotenv
import base64
from pathlib import Path

from mistralai import Mistral
from mistralai import ImageURLChunk
from mistralai.models import OCRResponse
from IPython.core.display import Markdown

load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")
ocr_model = os.getenv("MISTRAL_OCR_MODEL", "mistral-ocr-latest")
client = Mistral(api_key=api_key)

async def ocr_image(image_path: str) -> Markdown:
    base64_data_url = __get_image_data_url(image_path)
    markdown_string = await __run_ocr(base64_data_url)
    return Markdown(markdown_string)

async def __run_ocr(base64_data_url: str) -> str:
    image_response = await client.ocr.process_async(
        model=ocr_model,
        document=ImageURLChunk(image_url=base64_data_url),
        include_image_base64=True
    )
        
    return __get_markdown_with_images(image_response)

def __get_image_data_url(image_path: str) -> str:
    image_file = Path(image_path)
    assert image_file.is_file()

    encoded_image = base64.b64encode(image_file.read_bytes()).decode()
    return f"data:image/jpg;base64,{encoded_image}"


def __get_markdown_with_images(ocr_response: OCRResponse) -> str:    
    markdowns: list[str] = []
    # Extracting images from page
    for page in ocr_response.pages:
        image_data = {}
        for img in page.images:            
            image_data[img.id] = img.image_base64
        markdowns.append(__replace_images_in_markdown(page.markdown, image_data))
    return "\n\n".join(markdowns)

def __replace_images_in_markdown(markdown_string: str, images_dict:dict) -> str:
    for img_name, base64_str in images_dict.items():
        markdown_string = markdown_string.replace(f"![{img_name}]({img_name})", f"![{img_name}]({base64_str})")
    return markdown_string