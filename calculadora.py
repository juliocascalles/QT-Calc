import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLayout, QVBoxLayout, QLineEdit, QLabel,
    QPushButton, QGridLayout
)
from PySide6.QtCore import Qt


class Janela(QMainWindow):
    def __init__(self, titulo: str, parent=None):
        super().__init__(parent)
        self.layout: QLayout = QVBoxLayout()
        self.add_components()
        cw = QWidget()
        cw.setLayout(self.layout)
        self.setCentralWidget(cw)
        self.setWindowTitle(titulo)
        self.adjustSize()
        self.setFixedSize( self.width(), self.height() )        

    def add_components(self):
        ...


class BotaoNumero(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet('''
             BotaoNumero {
                font-size: 16px;
                background-color: #1e81b0;
                color: white;
                border-radius: 5px;
             }
             BotaoNumero:hover {
                background-color: #208F97;
                color: #BDD8DA;
             }
             BotaoNumero:pressed {
                background-color: #143D3F;
                color: cyan;
             }
        ''')
        self.setMinimumHeight(35)


class GridBotoes(QGridLayout):
    GRID_MASK = [
         ['C', '◄', '^', '/'],
         ['7', '8', '9', '*'],
         ['4', '5', '6', '-'],
         ['1', '2', '3', '+'],
         ['',  '0', '.', '='],
    ]

    def __init__(self, function: callable):
        super().__init__()
        for row in range( len(self.GRID_MASK) ):
            for col in range( len(self.GRID_MASK[row]) ):
                text = self.GRID_MASK[row][col]
                if not text:
                     continue
                button = BotaoNumero(text)
                button.clicked.connect(function)
                self.addWidget(button, row, col)


class Calculadora(Janela):
    def __init__(self, titulo: str='Calculadora', parent=None):
        self.display = None
        self.info    = None
        super().__init__(titulo, parent)

    def add_components(self):
        TEXT_MARGIN = 2
        # ----- Mostrador da calculadora (caixa de texto): ------
        display = QLineEdit()
        display.setReadOnly(True)
        display.setStyleSheet('font-size: 40px')
        display.setMinimumHeight(44)
        display.setAlignment(Qt.AlignmentFlag.AlignRight)
        margins = [TEXT_MARGIN]*4
        display.setTextMargins(*margins)
        self.layout.addWidget(display)
        self.display = display
        # ----- Última operação realizada (...Label): -----------
        info = QLabel()
        info.setStyleSheet('font-size: 10px')
        info.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.layout.addWidget(info)
        self.info = info
        # ------- Botões de números: ----------------------------
        grid = GridBotoes(self.click_botao)
        self.layout.addLayout(grid)
        # -------------------------------------------------------

    def click_botao(self):
        MSG_ERRO = '#ERRO'
        botao: QPushButton = self.sender()
        texto_botao = botao.text()
        if texto_botao == 'C':
            self.display.setText('')
            self.info.setText('')
            return
        expr_mat = self.info.text()
        vr_atual = self.display.text()
        if texto_botao == '.':
            if '.' in vr_atual:
                return
        if expr_mat == MSG_ERRO:
            expr_mat = ''
        if texto_botao == '◄':
            expr_mat = expr_mat[:-1]
            vr_atual = vr_atual[:-1]
        elif texto_botao == '=':
            MAX_DIGITOS = 12
            try:
                vr_atual = str( eval(expr_mat.replace('^', '**')) )
                if len(vr_atual) > MAX_DIGITOS and '.' in vr_atual:
                    inteiro, decimal = vr_atual.split('.')
                    precisao = MAX_DIGITOS-len(inteiro)-1
                    decimal = decimal[:precisao]
                    vr_atual = f"{inteiro}.{decimal}"
                expr_mat = vr_atual
            except Exception as e:
                print(f"""
                ======================
                      {e}
                ======================
                """)
                expr_mat = MSG_ERRO
        else:
            OPERACOES = '+-*/^'
            if texto_botao in OPERACOES:
                if expr_mat and expr_mat[-1] in OPERACOES:
                    print('>>>> Não pode incluir duas operações sem números entre elas.')
                    return
                vr_atual = ''
            else:
                vr_atual += texto_botao
            expr_mat += texto_botao
        self.info.setText(expr_mat)
        self.display.setText(vr_atual)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Calculadora()
    window.show()
    sys.exit( app.exec() )
