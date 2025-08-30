#install tectonic

from langchain_core.tools import tool
from datetime import datetime
from pathlib import Path
import subprocess
import shutil


# latex_content = r"""
# \documentclass{article}
# \begin{document}
# Hello, world! From Latex to PDF with Python
# \end{document} 
# """

@tool
def render_latex_pdf(latex_content: str) ->str:
    """Render a LaTeX document to PDF.

    Args:
        latex_content (str): The LaTeX document content as a string

    Returns:
        str: Path to the generate
    """
    
    if shutil.which("tectonic") is None:
        raise RuntimeError(
            "techtonic is not installed, Install it first on your system"
        )
    
    try:
        #step2: create directory
        output_dir = Path("output").absolute()
        output_dir.mkdir(exist_ok=True)


        #step3: setup filenames
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        tex_filename = f"paper_{timestamp}.tex"
        pdf_filename = f"paper_{timestamp}.pdf"

        #step4: export as tex & pdf
        tex_file = output_dir / tex_filename
        tex_file.write_text(latex_content)


        result = subprocess.run(
            ["tectonic", tex_filename, "--outdir", str(output_dir)],
            cwd=output_dir,
            capture_output=True, 
            text=True
        )
        
        final_pdf = output_dir / pdf_filename
        if not final_pdf.exists():
            raise FileNotFoundError("PDF file was not generated")
        
        print(f"Succesfully generated PDF at {final_pdf}")
        return str(final_pdf)
    
    except Exception as e:
        print(f"Error render LaTeX to PDF: {str(e)}")
        raise