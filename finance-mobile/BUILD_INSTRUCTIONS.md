# 📱 Instruções para Compilar APK

## Pré-requisitos Instalados ✅
- [ ] Java JDK 8 ou superior
- [ ] Android Studio com Android SDK
- [ ] Variáveis de ambiente configuradas (JAVA_HOME, ANDROID_HOME)

## Comandos para Compilar

### 1. Verificar requisitos
```bash
cordova requirements
```

### 2. Compilar APK de Debug
```bash
cordova build android
```

### 3. Compilar APK de Release (para publicação)
```bash
cordova build android --release
```

## Localização dos APKs

- **Debug APK**: `platforms/android/app/build/outputs/apk/debug/app-debug.apk`
- **Release APK**: `platforms/android/app/build/outputs/apk/release/app-release.apk`

## Testando o APK

### Opção 1: Emulador Android
```bash
cordova emulate android
```

### Opção 2: Dispositivo físico
```bash
cordova run android
```

## Solução de Problemas Comuns

### Erro: "SDK location not found"
- Verifique se ANDROID_HOME está configurado corretamente
- Reinicie o terminal após configurar as variáveis

### Erro: "Java not found"
- Verifique se JAVA_HOME está configurado
- Adicione %JAVA_HOME%\bin ao PATH

### Erro de permissões
- Execute o PowerShell como Administrador

## Configurações Adicionais

### Para assinar o APK (Release)
1. Gere uma keystore:
```bash
keytool -genkey -v -keystore finance-release-key.keystore -alias finance-key-alias -keyalg RSA -keysize 2048 -validity 10000
```

2. Configure no config.xml:
```xml
<platform name="android">
    <edit-config file="app/src/main/AndroidManifest.xml" mode="merge" target="/manifest/application">
        <application android:debuggable="false" />
    </edit-config>
</platform>
```

3. Crie arquivo build.json:
```json
{
    "android": {
        "release": {
            "keystore": "finance-release-key.keystore",
            "storePassword": "sua_senha",
            "alias": "finance-key-alias",
            "password": "sua_senha",
            "keystoreType": ""
        }
    }
}
```

4. Compile com assinatura:
```bash
cordova build android --release --buildConfig=build.json
```
