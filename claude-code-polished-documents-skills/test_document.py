#!/usr/bin/env python3
"""Create a simple test document for Document Polisher"""

from docx import Document
from docx.shared import Pt

# Create a new document
doc = Document()

# Add a title
title = doc.add_heading('Quarterly Business Review', 0)

# Add heading 1
h1 = doc.add_heading('Executive Summary', 1)

# Add a paragraph
p1 = doc.add_paragraph(
    'This report provides a comprehensive overview of our company\'s performance '
    'during the third quarter of 2024. We have seen significant growth across all '
    'key metrics, with revenue increasing by 35% year-over-year.'
)

# Add heading 2
h2 = doc.add_heading('Key Achievements', 2)

# Add a bulleted list
doc.add_paragraph('Launched three new product features', style='List Bullet')
doc.add_paragraph('Expanded to five new markets', style='List Bullet')
doc.add_paragraph('Increased customer satisfaction score to 4.8/5.0', style='List Bullet')

# Add another heading 2
h2 = doc.add_heading('Financial Performance', 2)

# Add paragraph
p2 = doc.add_paragraph(
    'Revenue for Q3 reached $12.5 million, representing a 35% increase compared '
    'to the same period last year. Operating expenses were kept under control at '
    '$8.2 million, resulting in a healthy profit margin of 34%.'
)

# Add heading 3
h3 = doc.add_heading('Revenue Breakdown', 3)

# Add numbered list
doc.add_paragraph('Product sales: $7.5M (60%)', style='List Number')
doc.add_paragraph('Service subscriptions: $3.8M (30%)', style='List Number')
doc.add_paragraph('Professional services: $1.2M (10%)', style='List Number')

# Add heading 1
h1 = doc.add_heading('Looking Forward', 1)

# Add paragraph
p3 = doc.add_paragraph(
    'As we move into Q4, we are focused on consolidating our gains and preparing '
    'for an even stronger 2025. Our pipeline is robust, and we are confident in '
    'our ability to continue this growth trajectory.'
)

# Save the document
doc.save('test_document.docx')
print("Test document created: test_document.docx")
