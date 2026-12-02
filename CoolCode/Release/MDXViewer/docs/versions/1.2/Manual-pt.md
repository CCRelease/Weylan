---
language: pt
source_language: es
manual_version: 1.2
source_commit: 160bcdd4537b239eb3276fa2fa63a05f0c83694a
---

# Manual do MDX Viewer

Windows 1.19.0 · Linux 1.3.0

O MDXViewer permite ler e editar documentos Markdown e MDX, organizar pastas de documentação e exportar o resultado. Trabalha com arquivos locais; não requer uma conta. A interface está disponível em EN, ES, CA, FR, DE, IT e PT. Selecione o idioma na barra principal para alterá-lo imediatamente.

[Voltar à página do MDX Viewer](https://coolcode.ai/productos/mdxviewer?culture=pt) · [Início rápido em inglês](https://github.com/CCRelease/Weylan/blob/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/docs/Quick-start-en.md)

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.19.0-windows.png" alt="MDX Viewer para Windows com a pré-visualização e o editor abertos" width="60%">

<img src="https://raw.githubusercontent.com/CCRelease/Weylan/160bcdd4537b239eb3276fa2fa63a05f0c83694a/CoolCode/Release/MDXViewer/screenshots/mdxviewer-1.3.0-linux.png" alt="Pré-visualização e editor do MDX Viewer no Linux" width="60%">

## Começar

1. Clique em **Abrir** e selecione um arquivo `.md`, `.markdown` ou `.mdx`. Também pode passar o caminho do arquivo ao iniciar a aplicação.
2. Use **Novo** para criar um documento. **Salvar** solicita uma localização na primeira vez; **Salvar como** permite escolher outra.
3. O botão de visualização alterna entre **Pré-visualização → Código → Ambos**. Em Ambos, arraste o separador para ajustar os painéis.
4. Escreva em Código e veja o resultado em Pré-visualização. O indicador de modificação da aba avisa sobre alterações não salvas.
5. Salve antes de fechar ou aceite conscientemente descartar as alterações quando solicitado. Exportar não salva o documento original.

Cada aba mantém o seu conteúdo e as suas alterações. Abrir outra aba não substitui uma edição pendente. Recarregar lê novamente o arquivo salvo; verifique o aviso se houver alterações no editor.

## Edição e formatação

A barra do editor oferece cabeçalhos, negrito, itálico, listas, links, tabelas, código, citações, imagens e componentes. Selecione o texto antes de aplicar a formatação. Os botões **Desfazer** e **Refazer** restauram ou reaplicam operações do editor. O duplo clique seleciona a palavra sem acrescentar o espaço seguinte.

O botão claro/escuro altera o tema do editor. O zoom afeta o texto e as imagens: use os botões −/+, **Ctrl + roda do mouse** ou **Ctrl +/−**; pressione **Ctrl+0** para voltar a 100 %. A sincronização vincula a posição entre o código e a pré-visualização e pode ser desativada na barra.

Exemplo de Markdown:

```markdown
# Mi documento

Texto **en negrita**, *en cursiva* y ~~tachado~~.

- Primer elemento
- Segundo elemento

| Tarea | Estado |
| --- | --- |
| Revisar | Pendiente |

[Enlace](https://example.com)
![Descripción de la imagen](assets/imagen.png)
```

As tabelas aceitam alinhamento, células vazias e o caractere `\|` escapado dentro de uma célula. São aceitas listas de tarefas `- [ ]` e `- [x]`. No tachado GFM, `~texto~` e `~~texto~~` são válidos; três ou mais tils consecutivos permanecem literais fora de blocos de código. Para subscrito, use `<sub>texto</sub>`.

## Pesquisar e navegar

**Pesquisar** localiza texto no documento atual. Enter avança e Shift+Enter retrocede; Escape fecha a pesquisa.

O explorador permite abrir várias pastas, exibidas uma abaixo da outra. Expanda os ramos e clique uma vez em um documento para abri-lo. O filtro por nome/caminho pesquisa arquivos dentro das raízes abertas. A caixa de seleção de pastas com documentos oculta ramos sem MD, MDX ou Markdown; mantém as pastas ancestrais. Fechar uma raiz no explorador não fecha suas abas.

**Pesquisar no conteúdo** pesquisa texto literal em todas as raízes abertas. Permite diferenciar maiúsculas de minúsculas, cancelar e navegar até uma ocorrência. Inclui alterações não salvas de documentos que já têm um caminho; documentos novos sem caminho não fazem parte da pesquisa global. Raízes sobrepostas não duplicam resultados. Se o conteúdo mudar depois da pesquisa, o aplicativo detecta que o resultado ficou desatualizado.

A pesquisa tem limites: 500 ocorrências, 5.000 documentos, 128 MiB e 100.000 entradas; cada documento admite até 8 MiB. Um aviso de pesquisa parcial indica que nem todo o conteúdo foi verificado. Links simbólicos não são seguidos.

## Criar, renomear, mover e excluir

Abra o menu de contexto do explorador para criar documentos ou pastas, renomear, mover ou enviar para a lixeira. Sempre confira os caminhos de origem/destino e as referências afetadas.

Ao renomear ou mover, você pode ativar **Atualizar links relativos**. A revisão compara as referências atuais e propostas dentro da raiz selecionada. Você deve salvar ou descartar as edições pendentes dessa raiz antes de atualizar os links. Recarregar documentos reescritos reinicia o histórico de desfazer. As referências provenientes de outras raízes ou aplicativos ficam fora dessa revisão.

A operação verifica se os arquivos foram alterados externamente. Não sobrescreve destinos existentes nem move raízes abertas. Para enviar à lixeira, é necessário resolver as alterações não salvas. Se uma recuperação falhar, mantenha as cópias de recuperação e consulte o local indicado: não as exclua antes de verificar o estado dos arquivos.

## Inserir e editar imagens

Salve primeiro o documento para ter uma pasta onde salvar as imagens. Clique em **Imagem…**, escolha um arquivo ou cole uma imagem da área de transferência. Se o botão de colar não estiver disponível no Linux, tente Ctrl+V dentro da caixa de diálogo.

Configure o texto alternativo, a largura, o alinhamento, as margens, a borda, os cantos arredondados e a sombra. **Recortar e anotar…** permite recorte retangular, lápis, linha, seta, retângulo, elipse, texto e borracha. O editor tem zoom e histórico próprios; desfazer nessa caixa de diálogo afeta a imagem em edição.

Ao confirmar, uma cópia PNG é criada e uma referência relativa é inserida. A imagem original permanece intacta. Cancelar não modifica o documento. As anotações são incorporadas aos pixels da cópia; não são objetos independentes após salvar. Se você mover o documento para fora do MDXViewer, mova também os recursos ou verifique os caminhos.

## Componentes MDX e diagramas

O menu **Componentes** fica na barra do editor. Insere modelos de avisos, cartões, grupos de cartões, etapas, acordeões e opções de layout compatíveis com o renderizador compartilhado com o DocPortal. O conteúdo dentro desses componentes pode conter Markdown.

```mdx
<Note>
Esta nota contiene **información importante**.
</Note>

<CardGroup cols="2">
<Card title="Preparar">
Escribe el documento.
</Card>
<Card title="Compartir">
Revisa y exporta.
</Card>
</CardGroup>
```

Esses componentes são extensões compatíveis com o MDXViewer; seus nomes não fazem parte do padrão Markdown/GFM. JavaScript, imports e componentes React arbitrários não são executados. Componentes desconhecidos são exibidos como texto e geram um aviso. Os acordeões podem ser expandidos no visualizador; no DOCX, seu conteúdo é exibido.

Para um diagrama, use um bloco de código com a linguagem `mermaid`. Os erros de sintaxe são exibidos ao renderizar/exportar; não são substituídos silenciosamente por um desenho diferente.

## Compartilhar e exportar

O menu **Exportar** usa o conteúdo atual do editor, inclusive alterações não salvas. Não altera o arquivo original. Operações longas exibem o status e, quando disponível, permitem o cancelamento. Em caso de erro ou cancelamento, o arquivo de destino anterior é preservado.

| Formato | Uso recomendado | O que contém |
| --- | --- | --- |
| PDF | Entregar um documento para leitura ou impressão | Páginas renderizadas, imagens e diagramas |
| HTML autônomo | Abrir o documento em um navegador sem sua pasta de recursos | Página completa, estilos e recursos locais incorporados |
| Fragmento HTML | Integrar o conteúdo a outra página ou editor | Somente o conteúdo HTML; o estilo global depende da página de destino |
| Copiar fragmento | Colar o conteúdo em uma ferramenta compatível com HTML | O mesmo fragmento, na área de transferência |
| ZIP com recursos | Entregar os arquivos de origem para continuar editando | Documento de entrada, documentos vinculados e recursos locais |
| DOCX | Editar o resultado em um processador de texto | Texto, listas e tabelas nativas; imagens incorporadas |

**HTML:** os diagramas são incluídos como SVG. Um fragmento não inclui a estrutura completa de uma página nem seus estilos globais; por isso, pode ter outra aparência quando colado em outro lugar.

**ZIP:** preserva os caminhos sob `content/` e adiciona um manifesto que identifica o documento de entrada. Extraia o ZIP completo antes de abri-lo. Inclui instantâneos das abas abertas e lê do disco os documentos fechados. Não baixa recursos externos. Suporta até 2.000 arquivos e 128 MiB descompactados.

**DOCX:** preserva colunas de cartões, painéis de avisos, tabelas aninhadas e células mescladas, alinhamento, quebras de página e agrupamento de parágrafos. Mermaid e SVG são convertidos em PNG. Não reproduz CSS arbitrário nem interatividade. A paginação depende do processador de texto e de suas fontes. Foi validado com Open XML e revisado com LibreOffice e Microsoft Word 2021. No Word, também foram testadas a edição, o salvamento e a reabertura de cópias.

As imagens locais devem estar dentro da raiz aberta mais específica que contém o documento; sem uma raiz aberta, o escopo é a pasta do documento. Se uma exportação indicar que um recurso `../` está fora do escopo, abra a pasta superior apropriada no explorador de arquivos. Links simbólicos não são seguidos e imagens remotas não são baixadas para exportação.

## Atalhos

| Ação | Atalho |
| --- | --- |
| Novo / Abrir | Ctrl+N / Ctrl+O |
| Guardar / Guardar como | Ctrl+S / Ctrl+Shift+S |
| Procurar no documento / nas pastas | Ctrl+F / Ctrl+Shift+F |
| Fechar separador | Ctrl+W |
| Separador seguinte / anterior | Ctrl+Tab / Ctrl+Shift+Tab |
| Só Pré-visualização / Só Código | Ctrl+1 / Ctrl+2 |
| Zoom / Repor zoom | Ctrl +/− ou Ctrl+roda / Ctrl+0 |
| Recarregar | F5 |

Os comandos de formatação dependem do foco do editor. Para escolher Ambos, use o botão de vista da barra. O explorador pode ser mostrado ou ocultado através do respetivo botão.

## Fechar, instalar e atualizar

Quando o tabuleiro estiver disponível, fechar a janela pode deixar a aplicação no tabuleiro. Use **Sair** no respetivo menu para terminar completamente a aplicação. No Linux sem tabuleiro, fechar termina a aplicação. As preferências são guardadas separadamente dos documentos; desinstalar não elimina os seus documentos.

**Windows:** o instalador cria atalhos no Ambiente de Trabalho e no menu Iniciar. É necessário o WebView2 Runtime; a distribuição inclui o .NET. Para atualizar, feche o MDXViewer e execute o novo instalador. Para desinstalar, utilize Aplicações instaladas do Windows.

**Linux:** o pacote DEB instala as dependências, a entrada no menu e o atalho no ambiente de trabalho para os utilizadores existentes com uma pasta de ambiente de trabalho. Use `sudo apt install ./archivo.deb`; para remover a aplicação, `sudo apt remove coolcode-mdxviewer-linux`. Pode ser necessário marcar o iniciador como fidedigno no ambiente de trabalho.

**Portátil:** extraia o arquivo completo para uma nova pasta; não misture ficheiros de versões diferentes. Execute MDXViewer.exe ou MDXViewer.Linux. Guarde os documentos numa pasta independente antes de eliminar uma versão portátil. A extração não cria atalhos nem instala dependências do sistema.

## Resolver problemas comuns

- **Não vejo um componente como noutra ferramenta:** verifique se está entre os modelos de Componentes. O MDXViewer não executa um projeto React.
- **A imagem não aparece:** verifique o caminho, a existência do arquivo e a raiz aberta. Use Inserir imagem para criar uma cópia local compatível.
- **A exportação não é concluída:** verifique a mensagem de erro, os recursos ausentes e a sintaxe do Mermaid. Cancelar mantém o destino anterior.
- **Os links falham depois de mover arquivos:** repita a movimentação pelo explorador com a verificação de referências; movimentações externas não atualizam os links.
- **O Linux não abre a janela:** verifique o GTK3, o WebKitGTK 4.1 e a disponibilidade de uma sessão gráfica. A versão portátil inclui o .NET, mas não essas bibliotecas do sistema.
- **A formatação muda no Word ou no LibreOffice:** verifique as fontes disponíveis e as quebras; DOCX é editável e pode ser repaginado. Use PDF se precisar preservar a apresentação renderizada.

Os arquivos de Samples permitem praticar com documentos de teste antes de modificar documentação importante.
