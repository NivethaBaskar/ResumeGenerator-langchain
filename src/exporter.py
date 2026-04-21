import io
import markdown
from xhtml2pdf import pisa

def generate_pdf(markdown_text):
    # Convert Markdown to HTML
    content_html = markdown.markdown(markdown_text)
    
    # Wrap in a professional template
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            @page {{
                size: a4;
                margin: 2cm;
            }}
            body {{
                font-family: 'Helvetica', 'Arial', sans-serif;
                font-size: 10pt;
                line-height: 1.4;
                color: #1a1a1a;
            }}
            h1 {{
                font-size: 24pt;
                color: #333;
                text-align: center;
                margin-bottom: 0;
            }}
            h2 {{
                font-size: 14pt;
                border-bottom: 1px solid #666;
                color: #444;
                margin-top: 15pt;
                text-transform: uppercase;
            }}
            p, li {{
                margin-bottom: 4pt;
            }}
            ul {{
                margin-left: 15pt;
            }}
            .contact-info {{
                text-align: center;
                font-size: 9pt;
                color: #666;
                margin-bottom: 20pt;
            }}
            strong {{
                color: #000;
            }}
        </style>
    </head>
    <body>
        {content_html}
    </body>
    </html>
    """
    
    # Generate PDF in memory
    pdf_out = io.BytesIO()
    pisa_status = pisa.CreatePDF(html_template, dest=pdf_out)
    
    if pisa_status.err:
        return None
    
    pdf_out.seek(0)
    return pdf_out
