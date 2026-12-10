# VORTEX – APK (Kivy + WebView)

O app abre `www/index.html` dentro de um WebView (com câmera, microfone e seletor de arquivos).

Estrutura:
- `main.py` – app Kivy que cria o WebView
- `java/org/vortex/VxChromeClient.java` – permissões e upload de arquivos
- `www/index.html` – o seu site
- `buildozer.spec` – configuração do APK

## Gerar o APK
Buildozer só roda em Linux/WSL2 (não direto no Windows/Mac).

**Opção A – WSL2/Linux no VS Code:** abra a pasta, Terminal > Executar Tarefa > "Gerar APK (debug)" (ou `./build.sh`). O APK sai em `bin/`.

**Opção B – GitHub (sem instalar nada):** suba a pasta num repositório, vá em Actions > "Build APK" > Run workflow e baixe o `vortex-apk` em Artifacts.

Instalar no celular: copie o .apk, permita "fontes desconhecidas" e abra.
