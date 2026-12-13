from datetime import date
from io import BytesIO

from fastapi import HTTPException
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from sqlalchemy.orm import Session

from app.repositories import export_repository


def export_expenses(
    db: Session,
    current_user,
    start_date: date | None = None,
    end_date: date | None = None
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="Start date cannot be after end date"
        )

    expenses = export_repository.get_expenses_for_export(
        db,
        current_user.id,
        start_date,
        end_date
    )

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Expenses"

    headers = ["Description", "Amount (INR)", "Date", "Payment Method"]
    sheet.append(headers)

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="2563EB",
            end_color="2563EB",
            fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    total = 0

    for expense in expenses:
        sheet.append([
            expense.description,
            expense.amount,
            expense.expense_date,
            expense.payment_method
        ])
        total += expense.amount

    total_row = sheet.max_row + 1
    sheet.cell(row=total_row, column=1, value="Total")
    sheet.cell(row=total_row, column=2, value=total)

    sheet.cell(row=total_row, column=1).font = Font(bold=True)
    sheet.cell(row=total_row, column=2).font = Font(bold=True)

    # Adjust column widths
    for column in sheet.columns:
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        sheet.column_dimensions[
            get_column_letter(column[0].column)
        ].width = min(max_length + 4, 45)

    # Format amount cells as INR
    for row in range(2, total_row + 1):
        sheet.cell(row=row, column=2).number_format = '₹#,##0.00'

    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    return output