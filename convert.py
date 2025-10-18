from io import BytesIO
from PIL import Image
import subprocess
import os
import tempfile

def convert_to_pdf(file_stream, filename):
    ext = os.path.splitext(filename)[1].lower()

    # ---- Image files ----
    if ext in [".jpg", ".jpeg", ".png", ".bmp", ".tiff"]:
        img = Image.open(file_stream).convert("RGB")
        pdf_bytes = BytesIO()
        img.save(pdf_bytes, "PDF")
        pdf_bytes.seek(0)
        return pdf_bytes, filename.rsplit('.', 1)[0] + ".pdf"

    # ---- Other files (Word, Excel, PowerPoint, text, HTML) ----
    else:
        # Save temporarily to a temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp_input:
            tmp_input.write(file_stream.read())
            tmp_input_path = tmp_input.name

        tmp_output_path = tmp_input_path.rsplit('.', 1)[0] + ".pdf"
        subprocess.run(["unoconv", "-f", "pdf", "-o", tmp_output_path, tmp_input_path], check=True)

        # Read the converted PDF into memory
        with open(tmp_output_path, "rb") as f:
            pdf_bytes = BytesIO(f.read())

        # Clean up temp files
        os.remove(tmp_input_path)
        os.remove(tmp_output_path)

        pdf_bytes.seek(0)
        return pdf_bytes, filename.rsplit('.', 1)[0] + ".pdf"
