from flask import Flask, render_template, request, send_file
from fpdf import FPDF
import io

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_pdf():
    # استقبال البيانات من الواجهة
    name = request.form.get('name', 'Hussam')
    title = request.form.get('title', 'Developer')
    email = request.form.get('email', '')
    phone = request.form.get('phone', '')
    about = request.form.get('about', '')
    skills = request.form.get('skills', '')
    experience = request.form.get('experience', '')

    # صناعة ملف الـ PDF برمجياً بتنسيق أنيق
    pdf = FPDF()
    pdf.add_page()
    
    # اسم الشخص عريض وكبير
    pdf.set_font("Helvetica", style="B", size=26)
    pdf.set_text_color(30, 30, 40)
    pdf.cell(0, 12, name, ln=True)
    
    # المسمى الوظيفي بلون مميز
    pdf.set_font("Helvetica", style="I", size=14)
    pdf.set_text_color(124, 58, 237) # بنفسجي فخم
    pdf.cell(0, 10, title, ln=True)
    pdf.ln(4)
    
    # معلومات التواصل
    pdf.set_text_color(100, 100, 110)
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 5, f"Email: {email}  |  Phone: {phone}", ln=True)
    pdf.line(10, pdf.get_y() + 4, 200, pdf.get_y() + 4) # خط فاصل فخم
    pdf.ln(8)
    
    # أقسام السيرة الذاتية الأساسية
    sections = [
        ("About Me", about),
        ("Skills", skills),
        ("Experience & Projects", experience)
    ]
    
    for heading, content in sections:
        pdf.set_font("Helvetica", style="B", size=14)
        pdf.set_text_color(30, 30, 40)
        pdf.cell(0, 8, heading, ln=True)
        pdf.ln(2)
        pdf.set_font("Helvetica", size=11)
        pdf.set_text_color(60, 60, 70)
        pdf.multi_cell(0, 6, content)
        pdf.ln(6)
    
    # تحويل الـ PDF لملف جاهز للتحميل فوراً
    pdf_output = io.BytesIO()
    pdf.output(pdf_output)
    pdf_output.seek(0)
    
    return send_file(
        pdf_output, 
        mimetype='application/pdf', 
        as_attachment=True, 
        download_name=f'{name}_Resume.pdf'
    )

if __name__ == '__main__':
    app.run(debug=True)