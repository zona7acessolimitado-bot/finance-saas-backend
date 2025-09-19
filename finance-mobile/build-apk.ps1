# Script PowerShell para compilar APK da aplicação Finance
# Execute como Administrador se necessário

Write-Host "🚀 Iniciando compilação do APK..." -ForegroundColor Green

# Verificar se estamos no diretório correto
if (-not (Test-Path "config.xml")) {
    Write-Host "❌ Erro: Execute este script no diretório finance-mobile" -ForegroundColor Red
    exit 1
}

# Verificar requisitos
Write-Host "🔍 Verificando requisitos..." -ForegroundColor Yellow
cordova requirements

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Requisitos não atendidos. Instale Java JDK e Android SDK primeiro." -ForegroundColor Red
    Write-Host "📖 Consulte BUILD_INSTRUCTIONS.md para detalhes" -ForegroundColor Yellow
    exit 1
}

# Limpar builds anteriores
Write-Host "🧹 Limpando builds anteriores..." -ForegroundColor Yellow
cordova clean android

# Compilar APK de debug
Write-Host "🔨 Compilando APK de debug..." -ForegroundColor Yellow
cordova build android

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ APK de debug compilado com sucesso!" -ForegroundColor Green
    Write-Host "📱 Localização: platforms\android\app\build\outputs\apk\debug\app-debug.apk" -ForegroundColor Cyan
    
    # Verificar se o arquivo existe
    $apkPath = "platforms\android\app\build\outputs\apk\debug\app-debug.apk"
    if (Test-Path $apkPath) {
        $fileSize = (Get-Item $apkPath).Length / 1MB
        Write-Host "📊 Tamanho do APK: $([math]::Round($fileSize, 2)) MB" -ForegroundColor Cyan
    }
} else {
    Write-Host "❌ Erro na compilação. Verifique os logs acima." -ForegroundColor Red
    exit 1
}

Write-Host "🎉 Processo concluído!" -ForegroundColor Green
Write-Host "💡 Para compilar APK de release, execute: cordova build android --release" -ForegroundColor Yellow
