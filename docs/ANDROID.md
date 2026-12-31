# Medição no Android

## 1. Separar primeira inicialização das seguintes

Faça três medições distintas:

1. **Cold start inicial:** primeira abertura após instalar/limpar dados. Pode incluir download do conteúdo integrado.
2. **Cold start com conteúdo já baixado:** force o fechamento e abra novamente sem limpar os dados.
3. **Warm start:** volte ao app em segundo plano e retorne.

Não compare a primeira abertura com as seguintes como se fossem a mesma condição.
Não apague os dados/cache antes do teste: isso força novamente downloads e distorce o resultado.

## 2. Capturar o perfil

No editor, abra **View > MicroProfiler** (atalho `Ctrl+F6` quando houver teclado).
Faça a ação que deseja medir e salve/exporte a captura, se a versão oferecer essa opção.

Para investigar abertura do projeto, use sempre o mesmo arquivo `.rbxl`/`.rbxlx`.
Para investigar Play, use sempre o mesmo lugar e o mesmo conjunto de ações.

## 3. Registrar condições

Para cada teste, anote:
- modelo do aparelho e versão do Android;
- versão/commit do Rustudio;
- tamanho do projeto;
- rede (Wi-Fi/dados) e se o conteúdo já foi baixado;
- tempo até o editor ficar utilizável;
- travamentos ou mensagens de erro.

## 4. Limite do Termux

O Termux não consegue, por padrão, instrumentar internamente outro aplicativo Android nem alterar seu APK.
Ele pode versionar arquivos, executar Python e enviar alterações ao GitHub.
Para alterar o comportamento de inicialização é necessário modificar o código Rustudio,
compilar uma nova APK em um ambiente com Android SDK/NDK e testar essa APK.

## 5. Conteúdo integrado

O README upstream documenta a instalação antecipada do conteúdo via
`rustudio --install-studio-content` em plataformas com CLI. Não presuma que esse
comando esteja disponível no APK Android. No Android, deixe o primeiro download terminar
uma vez e mantenha os dados do app para que o conteúdo persistido possa ser reutilizado.
