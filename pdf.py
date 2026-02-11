import re
import os
from fpdf import FPDF
from flask import send_file

class Pdf:
    def __init__(self, cliente):
        self.cliente = cliente

    def calculo_valor_total_servico(self):
        text_servico = str(self.cliente[5]) if self.cliente[5] else ""
        valores = re.findall(r'\((\d+[\.,]?\d*)\)', text_servico)
        valor_total = 0.0

        for valor in valores:
            valor = valor.replace(',', '.')
            try:
                valor_total += float(valor)
            except ValueError:
                continue
        
        return valor_total
    
    def criacao_do_recibo(self):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font('Arial', 'B', 16)

        pdf.cell(190, 10, "OFICINA PANORAMA - RECIBO", ln=True, align='C')
        pdf.ln(10)

        pdf.set_font("Arial", "", 12)
        pdf.cell(190, 8, f"Cliente: {str(self.cliente[1])}", ln=True)
        pdf.cell(190, 8, f"CPF: {str(self.cliente[3])}", ln=True)
        pdf.ln(5)

        pdf.set_fill_color(200, 220, 255)
        pdf.set_font("Arial", "B", 11)
        pdf.cell(190, 10, " DESCRIÇÃO DOS SERVIÇOS E VALORES", border=1, fill=True, ln=True)

        pdf.set_font("Arial", "", 11)
        texto_corpo = str(self.cliente[5]) if self.cliente[5] else "Nenhum detalhe informado."
        pdf.multi_cell(190, 10, texto_corpo, border=1)

        pdf.set_x(10) 
        total = self.calculo_valor_total_servico()
        pdf.set_font("Arial", "B", 12)
        
        total_formatado = f"{total:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
        
        pdf.cell(190, 12, f"VALOR TOTAL: R$ {total_formatado}  ", border=1, ln=True, align='R')

        home = os.path.expanduser("~")
        caminho_downloads = os.path.join(home, "Downloads")
        nome_arquivo = f"Recibo_{str(self.cliente[1]).replace(' ', '_')}.pdf"
        caminho_final = os.path.join(caminho_downloads, nome_arquivo)

        pdf.output(caminho_final)

        return send_file(caminho_final, as_attachment=True)