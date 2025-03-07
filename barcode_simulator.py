import time
from pynput.keyboard import Controller, Key

# Função que emula a digitação e pressionamento de Enter
def emulate_typing(text):
    keyboard_controller = Controller()

    # Digitar o texto
    # keyboard_controller.type(text)
    for char in text:
        keyboard_controller.press(char)
        time.sleep(0.001)
        keyboard_controller.release(char)
        time.sleep(0.001)

    # Pressionar Enter
    keyboard_controller.press(Key.enter)
    keyboard_controller.release(Key.enter)

# Receber o input do usuário no terminal
text_input = input("Digite o código de barras: ")
time.sleep(4)

# Emular a digitação e pressionar Enter
emulate_typing(text_input)