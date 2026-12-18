import FreeSimpleGUI as sg

def soma(n1, n2):
    return n1 + n2

def subtracao(n1, n2):
    return n1 - n2

def multiplicacao(n1, n2):
    return n1 * n2

def divisao(n1, n2):
    if n2 == 0:
        raise ZeroDivisionError
    return n1 / n2


OPERACOES = {
    '+': soma,
    '-': subtracao,
    'X': multiplicacao,
    '/': divisao,
}


def formatar_numero(valor):
    if isinstance(valor, float) and valor.is_integer():
        valor = int(valor)
    texto = str(valor)
    return texto.replace('.', ',')


def texto_para_float(texto):
    return float(texto.replace(',', '.'))

# ---------- Paleta verde água ----------
FUNDO = '#0B1D1C'            # fundo da janela
FUNDO_VISOR = '#102927'      # fundo do visor
TEXTO_CLARO = '#E6FFFB'      # números do visor e botões
TEXTO_SUAVE = '#6FB8AD'      # histórico da conta
TEXTO_ESCURO = '#062320'     # texto sobre botões claros

COR_NUMERO = (TEXTO_CLARO, '#173533')
HOVER_NUMERO = (TEXTO_CLARO, '#214744')
COR_FUNCAO = ('#B8F2E8', '#24504B')
HOVER_FUNCAO = ('#B8F2E8', '#2E625C')
COR_OPERADOR = (TEXTO_ESCURO, '#2EC4B6')
HOVER_OPERADOR = (TEXTO_ESCURO, '#4FD6C9')
COR_IGUAL = (TEXTO_ESCURO, '#8EEBDD')
HOVER_IGUAL = (TEXTO_ESCURO, '#ABF3E8')

sg.theme_add_new('VerdeAgua', {
    'BACKGROUND': FUNDO,
    'TEXT': TEXTO_CLARO,
    'INPUT': FUNDO_VISOR,
    'TEXT_INPUT': TEXTO_CLARO,
    'SCROLL': FUNDO_VISOR,
    'BUTTON': COR_NUMERO,
    'PROGRESS': ('#2EC4B6', FUNDO_VISOR),
    'BORDER': 0,
    'SLIDER_DEPTH': 0,
    'PROGRESS_DEPTH': 0,
})
sg.theme('VerdeAgua')

FONTE_BOTAO = ('Segoe UI Semibold', 16)
FONTE_VISOR = ('Segoe UI Light', 34)
FONTE_HISTORICO = ('Segoe UI', 11)

ESTILOS = {
    'numero': (COR_NUMERO, HOVER_NUMERO),
    'funcao': (COR_FUNCAO, HOVER_FUNCAO),
    'operador': (COR_OPERADOR, HOVER_OPERADOR),
    'igual': (COR_IGUAL, HOVER_IGUAL),
}


def botao(texto, estilo='numero', key=None):
    cor, hover = ESTILOS[estilo]
    return sg.Button(texto, key=key or texto, size=(5, 2), font=FONTE_BOTAO,
                     button_color=cor, mouseover_colors=hover,
                     border_width=0, pad=(5, 5))


visor = sg.Column([
    [sg.Text('', font=FONTE_HISTORICO, key='conta', text_color=TEXTO_SUAVE,
             background_color=FUNDO_VISOR, justification='right', expand_x=True,
             pad=(16, (14, 0)))],
    [sg.Text('0', font=FONTE_VISOR, key='digitando', text_color=TEXTO_CLARO,
             background_color=FUNDO_VISOR, justification='right', expand_x=True,
             pad=(16, (0, 14)))],
], background_color=FUNDO_VISOR, expand_x=True, pad=(5, (5, 12)))

layout = [
    [visor],
    [botao('C', 'funcao', key='Limpar'), botao('⌫', 'funcao', key='backspace'),
     botao('%', 'funcao'), botao('÷', 'operador', key='/')],
    [botao('7'), botao('8'), botao('9'), botao('×', 'operador', key='X')],
    [botao('4'), botao('5'), botao('6'), botao('−', 'operador', key='-')],
    [botao('1'), botao('2'), botao('3'), botao('+', 'operador')],
    [botao('±', 'funcao', key='sinal'), botao('0'), botao(','), botao('=', 'igual')],
]

window = sg.Window('Calculadora', layout, background_color=FUNDO,
                   margins=(14, 14), font=FONTE_BOTAO, finalize=True)

primeiro_numero = ''
operador = ''
segundo_numero = ''

NUMEROS_E_VIRGULA = [str(n) for n in range(10)] + [',']
OPERADORES = ('+', '-', 'X', '/')
SIMBOLOS = {'+': '+', '-': '−', 'X': '×', '/': '÷'}


def resetar_estado():
    global primeiro_numero, operador, segundo_numero
    primeiro_numero = ''
    operador = ''
    segundo_numero = ''
    window['conta'].update('')
    window['digitando'].update('0')


def atualizar_visor():
    numero_atual = segundo_numero if operador else primeiro_numero
    window['digitando'].update(numero_atual if numero_atual != '' else '0')
    if operador:
        window['conta'].update(f'{primeiro_numero} {SIMBOLOS[operador]}')
    else:
        window['conta'].update('')


while True:
    evento, valores = window.read()

    if evento == sg.WIN_CLOSED:
        break

    if evento == 'Limpar':
        resetar_estado()
        continue

    if evento == 'backspace':
        if operador == '' and primeiro_numero:
            primeiro_numero = primeiro_numero[:-1]
        elif operador and segundo_numero:
            segundo_numero = segundo_numero[:-1]
        elif operador and not segundo_numero:
            operador = ''
        if primeiro_numero == '-':
            primeiro_numero = ''
        if segundo_numero == '-':
            segundo_numero = ''
        atualizar_visor()
        continue

    if evento == 'sinal':
        def inverter(numero):
            if numero in ('', '0'):
                return numero
            return numero[1:] if numero.startswith('-') else '-' + numero

        if operador:
            segundo_numero = inverter(segundo_numero)
        else:
            primeiro_numero = inverter(primeiro_numero)
        atualizar_visor()
        continue

    if evento == '%':
        try:
            if operador == '' and primeiro_numero:
                primeiro_numero = formatar_numero(texto_para_float(primeiro_numero) / 100)
            elif operador and segundo_numero:
                segundo_numero = formatar_numero(texto_para_float(segundo_numero) / 100)
            atualizar_visor()
        except ValueError:
            pass
        continue

    if evento in NUMEROS_E_VIRGULA:
        alvo = 'segundo_numero' if operador else 'primeiro_numero'
        valor_atual = segundo_numero if operador else primeiro_numero

        if evento == ',' and ',' in valor_atual:
            continue
        if evento == '0' and valor_atual == '0':
            continue
        if valor_atual == '0' and evento != ',':
            valor_atual = evento
        else:
            valor_atual += evento

        if operador:
            segundo_numero = valor_atual
        else:
            primeiro_numero = valor_atual

        atualizar_visor()
        continue

    if evento in OPERADORES:
        if primeiro_numero == '':
            continue

        if operador and segundo_numero:
            try:
                n1 = texto_para_float(primeiro_numero)
                n2 = texto_para_float(segundo_numero)
                resultado = OPERACOES[operador](n1, n2)
                primeiro_numero = formatar_numero(resultado)
                segundo_numero = ''
            except ZeroDivisionError:
                window['digitando'].update('Erro: ÷ por 0')
                resetar_estado()
                continue
            except ValueError:
                window['digitando'].update('Erro')
                resetar_estado()
                continue

        operador = evento
        atualizar_visor()
        continue

    if evento == '=':
        if primeiro_numero == '' or operador == '' or segundo_numero == '':
            continue

        try:
            n1 = texto_para_float(primeiro_numero)
            n2 = texto_para_float(segundo_numero)
            window['conta'].update(f'{primeiro_numero} {SIMBOLOS[operador]} {segundo_numero} =')
            resultado = OPERACOES[operador](n1, n2)
            resultado_formatado = formatar_numero(resultado)
            window['digitando'].update(resultado_formatado)

            primeiro_numero = resultado_formatado
            operador = ''
            segundo_numero = ''

        except ZeroDivisionError:
            window['digitando'].update('Erro: ÷ por 0')
            resetar_estado()
        except ValueError:
            window['digitando'].update('Erro')
            resetar_estado()

window.close()