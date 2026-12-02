---
language: pt
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual do Project Zipper

[Voltar à página do Project Zipper](https://coolcode.ai/productos/projectzipper?culture=pt)

O Project Zipper compacta uma solução do Visual Studio e permite recuperar espaço excluindo as pastas de compilação que você selecionar.

## Crie o ZIP

1. Abra o Project Zipper. Se preferir usar o clique com o botão direito no Explorador de Arquivos, clique em **Registrar / atualizar opções** uma vez. No Windows 11, pode estar em **Mostrar mais opções**.
2. Selecione a pasta raiz da sua solução. Use **sem pacotes NuGet** quando o destinatário puder restaurá-los. Use **incluindo pacotes NuGet** quando precisar da pasta local `packages`.
3. Abra o ZIP gerado e confira se ele contém o código e os arquivos de projeto esperados. As pastas `bin` e `obj` são ignoradas em ambas as opções. A solução original permanece na sua pasta.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-win-x64.png" alt="O Project Zipper 1.2.2 confirma que a compactação foi concluída">

## Confira o conteúdo

Compare a árvore do projeto com o arquivo ZIP extraído.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-tienda.png" alt="Árvore completa da solução no disco e do ZIP gerado" width="60%">

### Tamanhos aproximados

Estes números ilustram o efeito de excluir arquivos que podem ser regenerados. A economia em uma solução real depende do conteúdo dela.

| Solução | ZIP completo | ZIP com packages | ZIP sem packages |
| --- | ---: | ---: | ---: |
| Loja | 55,02 MiB | 13,01 MiB | 3,00 MiB |
| TiendaERP | 1.160,37 MiB | 248,08 MiB | 56,03 MiB |

No exemplo maior, o ZIP sem packages ficou 95,2 % menor. Ambos os exemplos contêm arquivos de teste que representam saídas de compilação e caches.

## Liberar espaço em disco

1. Abra **Limpar pastas bin e obj** no Project Zipper ou pelo menu de contexto.
2. Revise os caminhos, as caixas de seleção e o total antes de clicar em **Excluir pastas selecionadas…**. Verifique se as pastas selecionadas contêm apenas saídas de compilação.
3. Confirme a seleção. A exclusão é permanente. Ao compilar novamente, o Visual Studio pode regenerar as saídas.

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/screenshots/ProjectZipper-1.2.2-limpieza.png" alt="Quatro pastas de compilação, caixas de seleção e total" width="60%">

[Instalação e desinstalação](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/ProjectZipper/versions/1.2.2/INSTALL.md)
