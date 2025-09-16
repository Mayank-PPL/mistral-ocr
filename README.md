# Mistral OCR Demo

This repository provides utilities and example notebooks for performing OCR (Optical Character Recognition) on images using the Mistral AI API.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Mayank-PPL/mistral-ocr.git
   cd mistral-ocr
   ```

2. **Install core dependencies:**
   ```bash
   pip install -e .
   ```

3. **(Optional) Install notebook and example dependencies:**
   ```bash
   pip install -e '.[examples]'
   ```

## Usage

1. **Set up your environment variables:**

   Create a `.env` file in the project root with your Mistral API credentials:
   ```
   MISTRAL_API_KEY=your_api_key_here
   MISTRAL_OCR_MODEL=mistral-ocr-latest
   ```

2. **Run the example notebooks:**

   Open JupyterLab or Jupyter Notebook:
   ```bash
   jupyter lab
   ```
   or
   ```bash
   jupyter notebook
   ```

   Then open any notebook in the `examples/` folder and run the cells.

## Example

```python
from core.mistral_ocr import ocr_image
from IPython.display import display

async def main():
    image_path = "../images/ocr1.jpg"
    result = await ocr_image(image_path)
    display(result)

await main()
```

## Development

- All core code is in the `core/` directory.
- Example notebooks are in the `examples/` directory.

## License

MIT License

---

**Author:** Mayank 'DerperDoing' Bagchi