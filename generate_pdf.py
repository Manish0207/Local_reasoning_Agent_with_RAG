from reportlab.pdfgen import canvas

c = canvas.Canvas("test_document.pdf")
c.drawString(100, 750, "This is a test document for the DeepSeek Agent.")
c.drawString(100, 730, "It contains some sample text to verify the RAG functionality.")
c.drawString(100, 710, "Antigravity is testing the upload feature.")
c.save()
print("PDF created successfully.")
