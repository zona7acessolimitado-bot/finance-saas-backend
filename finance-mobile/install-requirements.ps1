# Script para instalar pré-requisitos automaticamente
# Execute como Administrador

Write-Host "🔧 Instalando pré-requisitos para compilar APK..." -ForegroundColor Green

# Verificar se está executando como administrador
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) {
    Write-Host "❌ Execute este script como Administrador!" -ForegroundColor Red
    Write-Host "💡 Clique com botão direito no PowerShell e selecione 'Executar como administrador'" -ForegroundColor Yellow
    exit 1
}

# Verificar se Chocolatey está instalado
if (-not (Get-Command choco -ErrorAction SilentlyContinue)) {
    Write-Host "📦 Instalando Chocolatey..." -ForegroundColor Yellow
    Set-ExecutionPolicy Bypass -Scope Process -Force
    [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
    iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
    
    # Recarregar PATH
    $env:PATH = [System.Environment]::GetEnvironmentVariable("PATH","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("PATH","User")
}

# Instalar Java JDK
Write-Host "☕ Instalando Java JDK 11..." -ForegroundColor Yellow
try {
    choco install openjdk11 -y
    Write-Host "✅ Java JDK instalado com sucesso!" -ForegroundColor Green
} catch {
    Write-Host "❌ Erro ao instalar Java JDK: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "💡 Instale manualmente: https://adoptium.net/temurin/releases/?version=11" -ForegroundColor Yellow
}

# Instalar Android Studio
Write-Host "🤖 Instalando Android Studio..." -ForegroundColor Yellow
try {
    choco install androidstudio -y
    Write-Host "✅ Android Studio instalado com sucesso!" -ForegroundColor Green
} catch {
    Write-Host "❌ Erro ao instalar Android Studio: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "💡 Instale manualmente: https://developer.android.com/studio" -ForegroundColor Yellow
}

# Configurar variáveis de ambiente
Write-Host "⚙️ Configurando variáveis de ambiente..." -ForegroundColor Yellow

# Encontrar JAVA_HOME
$javaHome = Get-ChildItem "C:\Program Files\Eclipse Adoptium\" -Directory | Select-Object -First 1
if ($javaHome) {
    $javaPath = $javaHome.FullName
    [Environment]::SetEnvironmentVariable("JAVA_HOME", $javaPath, "User")
    Write-Host "✅ JAVA_HOME configurado: $javaPath" -ForegroundColor Green
} else {
    Write-Host "⚠️ JAVA_HOME não configurado automaticamente" -ForegroundColor Yellow
}

# Configurar ANDROID_HOME
$androidHome = "$env:LOCALAPPDATA\Android\Sdk"
[Environment]::SetEnvironmentVariable("ANDROID_HOME", $androidHome, "User")
Write-Host "✅ ANDROID_HOME configurado: $androidHome" -ForegroundColor Green

# Atualizar PATH
$currentPath = [Environment]::GetEnvironmentVariable("PATH", "User")
$newPath = "$currentPath;$env:JAVA_HOME\bin;$env:ANDROID_HOME\platform-tools;$env:ANDROID_HOME\tools"
[Environment]::SetEnvironmentVariable("PATH", $newPath, "User")
Write-Host "✅ PATH atualizado" -ForegroundColor Green

Write-Host "🎉 Instalação concluída!" -ForegroundColor Green
Write-Host "🔄 Reinicie o PowerShell e execute:" -ForegroundColor Yellow
Write-Host "   cordova requirements" -ForegroundColor Cyan
Write-Host "   cordova build android" -ForegroundColor Cyan

Write-Host "📖 Para instalação manual, consulte: INSTALL_REQUIREMENTS.md" -ForegroundColor Yellow
