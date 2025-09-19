# 🔧 Instalação Automática dos Pré-requisitos

## ⚡ Instalação Rápida (Recomendado)

### 1. Instalar Java JDK
```powershell
# Usando Chocolatey (instale primeiro: https://chocolatey.org/install)
choco install openjdk11

# Ou baixe manualmente:
# https://adoptium.net/temurin/releases/?version=11
```

### 2. Instalar Android Studio
```powershell
# Usando Chocolatey
choco install androidstudio

# Ou baixe manualmente:
# https://developer.android.com/studio
```

### 3. Configurar Variáveis de Ambiente
```powershell
# Configure JAVA_HOME (ajuste o caminho conforme sua instalação)
[Environment]::SetEnvironmentVariable("JAVA_HOME", "C:\Program Files\Eclipse Adoptium\jdk-11.0.20.101-hotspot", "User")

# Configure ANDROID_HOME (ajuste o caminho conforme sua instalação)
[Environment]::SetEnvironmentVariable("ANDROID_HOME", "$env:LOCALAPPDATA\Android\Sdk", "User")

# Adicione ao PATH
$currentPath = [Environment]::GetEnvironmentVariable("PATH", "User")
$newPath = "$currentPath;$env:JAVA_HOME\bin;$env:ANDROID_HOME\platform-tools;$env:ANDROID_HOME\tools"
[Environment]::SetEnvironmentVariable("PATH", $newPath, "User")
```

## 🛠️ Instalação Manual Detalhada

### Passo 1: Java JDK
1. Acesse: https://adoptium.net/temurin/releases/?version=11
2. Baixe o JDK 11 para Windows x64
3. Execute o instalador
4. Anote o caminho de instalação (ex: `C:\Program Files\Eclipse Adoptium\jdk-11.0.20.101-hotspot`)

### Passo 2: Android Studio
1. Acesse: https://developer.android.com/studio
2. Baixe o Android Studio
3. Execute o instalador
4. Durante a instalação, certifique-se de instalar:
   - Android SDK
   - Android SDK Platform-Tools
   - Android SDK Build-Tools
5. Anote o caminho do SDK (geralmente: `C:\Users\SeuUsuario\AppData\Local\Android\Sdk`)

### Passo 3: Configurar Variáveis de Ambiente
1. Pressione `Win + R`, digite `sysdm.cpl` e pressione Enter
2. Clique em "Variáveis de Ambiente"
3. Em "Variáveis do usuário", clique em "Novo":
   - **Nome**: `JAVA_HOME`
   - **Valor**: Caminho do JDK (ex: `C:\Program Files\Eclipse Adoptium\jdk-11.0.20.101-hotspot`)
4. Clique em "Novo" novamente:
   - **Nome**: `ANDROID_HOME`
   - **Valor**: Caminho do Android SDK (ex: `C:\Users\SeuUsuario\AppData\Local\Android\Sdk`)
5. Edite a variável `PATH` e adicione:
   - `%JAVA_HOME%\bin`
   - `%ANDROID_HOME%\platform-tools`
   - `%ANDROID_HOME%\tools`

## ✅ Verificação da Instalação

Após instalar tudo, reinicie o PowerShell e execute:

```powershell
# Verificar Java
java -version

# Verificar Android SDK
adb version

# Verificar variáveis
echo $env:JAVA_HOME
echo $env:ANDROID_HOME

# Verificar requisitos Cordova
cordova requirements
```

## 🚀 Após Instalação

Quando tudo estiver instalado, volte ao diretório do projeto e execute:

```powershell
cd finance-mobile
cordova requirements
cordova build android
```

## 🆘 Solução de Problemas

### "Java não encontrado"
- Verifique se JAVA_HOME está configurado
- Reinicie o terminal após configurar

### "Android SDK não encontrado"
- Verifique se ANDROID_HOME está configurado
- Certifique-se de que o Android Studio foi instalado completamente

### "Permissão negada"
- Execute PowerShell como Administrador
- Verifique se o antivírus não está bloqueando

## 📱 Alternativa: Usar Android Studio

Se preferir, você pode:
1. Abrir o Android Studio
2. Criar um novo projeto
3. Importar a pasta `platforms/android`
4. Compilar diretamente no Android Studio
