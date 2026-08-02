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

sg.theme('DarkGrey13')

COR_NUMERO = ('#FFFFFF', '#3A3A3A')
COR_OPERADOR = ('#FFFFFF', '#FF9F0A')
COR_LIMPAR = ('#FFFFFF', '#D32F2F')
COR_IGUAL = ('#FFFFFF', '#2E7D32')

FONTE_BOTAO = ('Helvetica', 14, 'bold')
FONTE_VISOR = ('Helvetica', 26)
FONTE_HISTORICO = ('Helvetica', 10)

layout = [
    [sg.Text('', font=FONTE_HISTORICO, key='conta', size=(20, 1),
              justification='right', text_color='#AAAAAA')],
    [sg.Text('0', font=FONTE_VISOR, key='digitando', size=(20, 1),
              justification='right')],

    [sg.Button('Limpar', size=(12, 2), font=FONTE_BOTAO, button_color=COR_LIMPAR),
     sg.Button('⌫', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO, key='backspace'),
     sg.Button('%', size=(12, 2), font=FONTE_BOTAO, button_color=COR_OPERADOR),
     sg.Button('/', size=(12, 2), font=FONTE_BOTAO, button_color=COR_OPERADOR)],

    [sg.Button('7', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('8', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('9', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('X', size=(12, 2), font=FONTE_BOTAO, button_color=COR_OPERADOR)],

    [sg.Button('4', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('5', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('6', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('-', size=(12, 2), font=FONTE_BOTAO, button_color=COR_OPERADOR)],

    [sg.Button('1', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('2', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('3', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('+', size=(12, 2), font=FONTE_BOTAO, button_color=COR_OPERADOR)],

    [sg.Button('0', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO, key='0_duplo', expand_x=False),
     sg.Button(',', size=(12, 2), font=FONTE_BOTAO, button_color=COR_NUMERO),
     sg.Button('=', size=(25, 2), font=FONTE_BOTAO, button_color=COR_IGUAL, key='=')],
]

window = sg.Window('Calculadora', layout, element_justification='right', finalize=True)

primeiro_numero = ''
operador = ''
segundo_numero = ''

NUMEROS_E_VIRGULA = [str(n) for n in range(10)] + [',']
OPERADORES = ('+', '-', 'X', '/')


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
        window['conta'].update(f'{primeiro_numero} {operador}')
    else:
        window['conta'].update('')


while True:
    evento, valores = window.read()

    if evento == sg.WIN_CLOSED:
        break

    if evento == '0_duplo':
        evento = '0'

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
            window['conta'].update(f'{primeiro_numero} {operador} {segundo_numero} =')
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