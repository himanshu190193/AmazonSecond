import openpyxl



def get_row_count(filename,sheet_name):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheet_name]
    return sheet.max_row

def get_column_count(filename,sheet_name):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheet_name]
    return sheet.max_column

def read_data(filename,sheet_name,row_count,column_count):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheet_name]
    return sheet.cell(row=row_count,column=column_count).value

def write_data(filename,sheet_name,row_count,column_count):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheet_name]
    data = sheet.cell(row=row_count,column=column_count).value
    workbook.save(filename)
