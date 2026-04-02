from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report():
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []

    try:
        with open("log.txt", "r", encoding="utf-8") as f:
            for line in f:
                content.append(Paragraph(line, styles["Normal"]))
    except:
        content.append(Paragraph("No logs found", styles["Normal"]))

    doc.build(content)
    print("📄 Report Generated Successfully!")

if __name__ == "__main__":
    generate_report()