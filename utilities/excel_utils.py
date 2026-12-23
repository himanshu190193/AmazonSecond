from dataclasses import dataclass

import data
import openpyxl

def get_row_count(filename,Sheetname):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[Sheetname]
    return sheet.max_row

def get_column_count(filename,Sheetname):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[Sheetname]
    return sheet.max_column


def read_data(filename,Sheetname,row_count,column_count):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[Sheetname]
    return sheet.cell(row=row_count,column=column_count).value


def write_data(filename,Sheetname,row_count,column_count):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[Sheetname]
    sheet.cell(row=row_count,column=column_count).value = data


        