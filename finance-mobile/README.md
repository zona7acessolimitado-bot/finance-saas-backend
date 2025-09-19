# 📱 Finance App - Versão Mobile

Esta é a versão mobile da aplicação Finance, compilada usando Apache Cordova.

## 🚀 Como Compilar o APK

### Pré-requisitos
1. **Java JDK 8+** - [Download](https://www.oracle.com/java/technologies/downloads/)
2. **Android Studio** - [Download](https://developer.android.com/studio)
3. **Node.js** - [Download](https://nodejs.org/)

### Instalação Rápida
```bash
# 1. Instalar Cordova (se ainda não instalado)
npm install -g cordova

# 2. Verificar requisitos
cordova requirements

# 3. Compilar APK
cordova build android
```

### Usando o Script Automatizado
```powershell
# Execute no PowerShell como Administrador
.\build-apk.ps1
```

## 📁 Estrutura do Projeto

```
finance-mobile/
├── www/                    # Código da aplicação web
│   ├── index.html         # Aplicação principal (copiada de finance.html)
│   └── config.js          # Configurações Firebase
├── platforms/             # Plataformas compiladas
│   └── android/           # Projeto Android
├── config.xml            # Configuração Cordova
├── build-apk.ps1         # Script de compilação
└── BUILD_INSTRUCTIONS.md # Instruções detalhadas
```

## 🔧 Configurações

### Config.xml
- **Nome**: Finanças
- **ID**: com.finance.app
- **Versão**: 1.0.0
- **Orientação**: Portrait
- **SDK Mínimo**: Android 22 (Android 5.1)

### Permissões Incluídas
- ✅ Acesso à internet (HTTP/HTTPS)
- ✅ Chamadas telefônicas
- ✅ SMS
- ✅ Email
- ✅ Localização

## 📱 Testando o APK

### Emulador Android
```bash
cordova emulate android
```

### Dispositivo Físico
```bash
cordova run android
```

### Instalação Manual
1. Ative "Fontes desconhecidas" nas configurações do Android
2. Transfira o APK para o dispositivo
3. Toque no arquivo para instalar

## 🎯 Funcionalidades da App

- 💰 Gestão de contas bancárias
- 💳 Controle de cartões de crédito
- 📊 Relatórios e gráficos financeiros
- 🔄 Sincronização com Firebase
- 📱 Interface responsiva para mobile
- 🔐 Autenticação segura

## 🐛 Solução de Problemas

### Erro: "SDK location not found"
```bash
# Configure ANDROID_HOME
setx ANDROID_HOME "C:\Users\%USERNAME%\AppData\Local\Android\Sdk"
```

### Erro: "Java not found"
```bash
# Configure JAVA_HOME
setx JAVA_HOME "C:\Program Files\Java\jdk-11"
```

### Erro de permissões
- Execute PowerShell como Administrador
- Verifique se o antivírus não está bloqueando

## 📦 Distribuição

### APK de Debug
- Para testes e desenvolvimento
- Localização: `platforms/android/app/build/outputs/apk/debug/app-debug.apk`

### APK de Release
- Para publicação na Google Play Store
- Requer assinatura digital
- Localização: `platforms/android/app/build/outputs/apk/release/app-release.apk`

## 🔄 Atualizações

Para atualizar a aplicação:
1. Modifique os arquivos em `www/`
2. Execute `cordova build android`
3. Teste o novo APK

## 📞 Suporte

Para problemas específicos do Cordova:
- [Documentação Cordova](https://cordova.apache.org/docs/)
- [Guia Android](https://cordova.apache.org/docs/en/latest/guide/platforms/android/)
