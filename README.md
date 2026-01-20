# GSKIP

GSKIP é um **macro de teclado para Wayland/Hyprland** que automatiza pressionamentos de teclas **F** e **Space**.
A ativação/desativação é feita pressionando as teclas **ALT+K**.  
Este projeto é pensado para **uso pessoal, educativo ou testes**, e funciona em sistemas Linux rodando Wayland (como Arch Linux + Hyprland).  

## Funcionalidades
- Pressiona **F** e **Space** repetidamente de forma automática
- Ativado/desativado pela tecla **ALT+K**
- Compatível com Wayland/Hyprland usando `evdev` + `uinput`
- Ajuste fácil da velocidade no código (`time.sleep()`)

## Instalação
1. Instale dependências:
sudo pacman -S python-evdev

2. Identifique o seu teclado:
ls /dev/input/by-id/

3. Edite o arquivo skip.py com o caminho correto do teclado (KEYBOARD_PATH)

## Uso
Execute como root (necessário para captura e envio de teclas):
sudo python macro.py

- Pressione ALT+K para ligar/desligar o macro
- Pressione Ctrl + C para parar o script

Ajuste o time.sleep() no código para controlar a velocidade do macro.


## Avisos
Use por sua própria conta e risco.
Pode não ser permitido em jogos online ou aplicativos que detectem macros embora até o momento eu não tive problemas.
Projeto destinado apenas para fins educativos ou pessoais.

## Contribuição
Contribuições são bem-vindas!
Sinta-se livre para abrir issues ou pull requests para melhorias ou ajustes de compatibilidade.

Licença

MIT License © 2026 MOBSAD
Permissão é concedida, gratuitamente, a qualquer pessoa que obtenha uma cópia deste software e arquivos de documentação associados, para utilizar, copiar, modificar, mesclar, publicar, distribuir, sublicenciar e/ou vender cópias do software, desde que o aviso de copyright e esta permissão sejam incluídos em todas as cópias ou partes significativas do software.
O software é fornecido "como está", sem garantia de qualquer tipo, expressa ou implícita.
